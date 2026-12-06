// SPDX-License-Identifier: GPL-2.0-or-later

import AndariumCore
import CoreLocation
import PhotosUI
import SwiftUI
import UIKit

// MARK: - Coordinate Conversion (BD-09 <-> GCJ-02 <-> WGS-84)

enum CoordinateTransform {
    private static let xPi = Double.pi * 3000.0 / 180.0
    private static let a = 6378245.0
    private static let ee = 0.00669342162296594323

    /// Converts Baidu BD-09 coordinates to GCJ-02 (Mars coordinates).
    static func bd09ToGcj02(latitude: Double, longitude: Double) -> (latitude: Double, longitude: Double) {
        let x = longitude - 0.0065
        let y = latitude - 0.006
        let z = sqrt(x * x + y * y) - 0.00002 * sin(y * xPi)
        let theta = atan2(y, x) - 0.000003 * cos(x * xPi)
        let gcjLon = z * cos(theta)
        let gcjLat = z * sin(theta)
        return (gcjLat, gcjLon)
    }

    /// Converts GCJ-02 coordinates to standard WGS-84 coordinates (used by Linux /dev/gnssN & Android GNSS).
    static func gcj02ToWgs84(latitude: Double, longitude: Double) -> (latitude: Double, longitude: Double) {
        if outOfChina(latitude: latitude, longitude: longitude) {
            return (latitude, longitude)
        }
        let d = delta(latitude: latitude, longitude: longitude)
        return (latitude - d.latitude, longitude - d.longitude)
    }

    /// Converts Baidu BD-09 directly to WGS-84.
    static func bd09ToWgs84(latitude: Double, longitude: Double) -> (latitude: Double, longitude: Double) {
        let gcj = bd09ToGcj02(latitude: latitude, longitude: longitude)
        return gcj02ToWgs84(latitude: gcj.latitude, longitude: gcj.longitude)
    }

    /// Converts WGS-84 to Baidu BD-09.
    static func wgs84ToBd09(latitude: Double, longitude: Double) -> (latitude: Double, longitude: Double) {
        let gcj = wgs84ToGcj02(latitude: latitude, longitude: longitude)
        let z = sqrt(gcj.longitude * gcj.longitude + gcj.latitude * gcj.latitude) + 0.00002 * sin(gcj.latitude * xPi)
        let theta = atan2(gcj.latitude, gcj.longitude) + 0.000003 * cos(gcj.longitude * xPi)
        return (z * sin(theta) + 0.006, z * cos(theta) + 0.0065)
    }

    static func wgs84ToGcj02(latitude: Double, longitude: Double) -> (latitude: Double, longitude: Double) {
        if outOfChina(latitude: latitude, longitude: longitude) {
            return (latitude, longitude)
        }
        let d = delta(latitude: latitude, longitude: longitude)
        return (latitude + d.latitude, longitude + d.longitude)
    }

    private static func outOfChina(latitude: Double, longitude: Double) -> Bool {
        longitude < 72.004 || longitude > 137.8347 || latitude < 0.8293 || latitude > 55.8271
    }

    private static func delta(latitude: Double, longitude: Double) -> (latitude: Double, longitude: Double) {
        var dLat = transformLat(x: longitude - 105.0, y: latitude - 35.0)
        var dLon = transformLon(x: longitude - 105.0, y: latitude - 35.0)
        let radLat = latitude / 180.0 * Double.pi
        var magic = sin(radLat)
        magic = 1 - ee * magic * magic
        let sqrtMagic = sqrt(magic)
        dLat = (dLat * 180.0) / ((a * (1 - ee)) / (magic * sqrtMagic) * Double.pi)
        dLon = (dLon * 180.0) / (a / sqrtMagic * cos(radLat) * Double.pi)
        return (dLat, dLon)
    }

    private static func transformLat(x: Double, y: Double) -> Double {
        var ret = -100.0 + 2.0 * x + 3.0 * y + 0.2 * y * y + 0.1 * x * y + 0.2 * sqrt(abs(x))
        ret += (20.0 * sin(6.0 * x * Double.pi) + 20.0 * sin(2.0 * x * Double.pi)) * 2.0 / 3.0
        ret += (20.0 * sin(y * Double.pi) + 40.0 * sin(y / 3.0 * Double.pi)) * 2.0 / 3.0
        ret += (160.0 * sin(y / 12.0 * Double.pi) + 320 * sin(y * Double.pi / 30.0)) * 2.0 / 3.0
        return ret
    }

    private static func transformLon(x: Double, y: Double) -> Double {
        var ret = 300.0 + x + 2.0 * y + 0.1 * x * x + 0.1 * x * y + 0.1 * sqrt(abs(x))
        ret += (20.0 * sin(6.0 * x * Double.pi) + 20.0 * sin(2.0 * x * Double.pi)) * 2.0 / 3.0
        ret += (20.0 * sin(x * Double.pi) + 40.0 * sin(x / 3.0 * Double.pi)) * 2.0 / 3.0
        ret += (150.0 * sin(x / 12.0 * Double.pi) + 300.0 * sin(x / 30.0 * Double.pi)) * 2.0 / 3.0
        return ret
    }
}

// MARK: - Virtual Location Store

@MainActor
@Observable
final class VirtualLocationStore {
    static let shared = VirtualLocationStore()

    private enum Keys {
        static let enabled = "virtualLocationEnabled"
        static let latitude = "virtualLocationWgs84Lat"
        static let longitude = "virtualLocationWgs84Lon"
    }

    var isEnabled: Bool {
        didSet {
            UserDefaults.standard.set(isEnabled, forKey: Keys.enabled)
            onUpdate?()
        }
    }

    /// Stored in WGS-84 for direct injection into Virtio GNSS (/dev/gnssN).
    var latitude: Double {
        didSet {
            UserDefaults.standard.set(latitude, forKey: Keys.latitude)
        }
    }

    var longitude: Double {
        didSet {
            UserDefaults.standard.set(longitude, forKey: Keys.longitude)
        }
    }

    @ObservationIgnored var onUpdate: (@MainActor () -> Void)?

    private init() {
        let defaults = UserDefaults.standard
        self.isEnabled = defaults.bool(forKey: Keys.enabled)
        if defaults.object(forKey: Keys.latitude) != nil {
            self.latitude = defaults.double(forKey: Keys.latitude)
            self.longitude = defaults.double(forKey: Keys.longitude)
        } else {
            // Default: Tiananmen Square (WGS-84)
            self.latitude = 39.9087
            self.longitude = 116.3975
        }
    }

    func setGcj02Coordinate(latitude gcjLat: Double, longitude gcjLon: Double) {
        let wgs = CoordinateTransform.gcj02ToWgs84(latitude: gcjLat, longitude: gcjLon)
        self.latitude = wgs.latitude
        self.longitude = wgs.longitude
        self.isEnabled = true
        onUpdate?()
    }

    func setBaiduCoordinate(latitude bdLat: Double, longitude bdLon: Double) {
        let wgs = CoordinateTransform.bd09ToWgs84(latitude: bdLat, longitude: bdLon)
        self.latitude = wgs.latitude
        self.longitude = wgs.longitude
        self.isEnabled = true
        onUpdate?()
    }

    func setWgs84Coordinate(latitude: Double, longitude: Double) {
        self.latitude = latitude
        self.longitude = longitude
        self.isEnabled = true
        onUpdate?()
    }

    func currentFix() -> LocationFix {
        let now = Date()
        let nanos = Int64(now.timeIntervalSince1970 * 1_000_000_000)
        return LocationFix(
            utcNanoseconds: nanos,
            latitude: latitude,
            longitude: longitude,
            approximate: false,
            altitude: 35.0,
            ellipsoidalAltitude: 35.0,
            horizontalAccuracy: 5.0,
            verticalAccuracy: 5.0,
            speed: 0.0,
            speedAccuracy: 0.5,
            course: 0.0,
            courseAccuracy: 5.0
        )
    }
}

// MARK: - Virtual Camera Store

@MainActor
@Observable
final class VirtualCameraStore {
    static let shared = VirtualCameraStore()

    private enum Keys {
        static let enabled = "virtualCameraEnabled"
        static let imagePath = "virtualCameraImagePath"
    }

    var isEnabled: Bool {
        didSet {
            UserDefaults.standard.set(isEnabled, forKey: Keys.enabled)
            syncRuntimeOverride()
        }
    }

    private(set) var imagePath: String? {
        didSet {
            syncRuntimeOverride()
        }
    }

    private var cachedPreview: UIImage?

    var previewImage: UIImage? {
        if let cachedPreview { return cachedPreview }
        guard let imagePath, FileManager.default.fileExists(atPath: imagePath) else { return nil }
        let loaded = UIImage(contentsOfFile: imagePath)
        cachedPreview = loaded
        return loaded
    }

    private init() {
        let defaults = UserDefaults.standard
        self.isEnabled = defaults.bool(forKey: Keys.enabled)
        let savedPath = defaults.string(forKey: Keys.imagePath)
        if let savedPath, FileManager.default.fileExists(atPath: savedPath) {
            self.imagePath = savedPath
        } else {
            self.imagePath = nil
        }
        syncRuntimeOverride()
    }

    func savePhotoData(_ data: Data) -> Bool {
        return autoreleasepool {
            guard let image = UIImage(data: data) else { return false }
            let prepared = downsampleIfNeeded(normalizeOrientation(image), maxDimension: 1920.0)
            guard let jpegData = prepared.jpegData(compressionQuality: 0.88) else { return false }
            let url = photoStorageURL()
            do {
                try FileManager.default.createDirectory(at: url.deletingLastPathComponent(), withIntermediateDirectories: true)
                try jpegData.write(to: url, options: .atomic)
                self.cachedPreview = prepared
                self.imagePath = url.path
                self.isEnabled = true
                return true
            } catch {
                return false
            }
        }
    }

    /// Rotates the virtual photo 90 degrees clockwise and updates the active camera buffer safely.
    func rotateClockwise() -> Bool {
        guard let current = previewImage else { return false }
        return autoreleasepool {
            let rotated = rotateImageSafely(current, clockwise: true)
            guard let jpegData = rotated.jpegData(compressionQuality: 0.88) else { return false }
            let url = photoStorageURL()
            do {
                try jpegData.write(to: url, options: .atomic)
                self.cachedPreview = rotated
                self.imagePath = url.path
                return true
            } catch {
                return false
            }
        }
    }

    /// Rotates the virtual photo 90 degrees counter-clockwise and updates the active camera buffer safely.
    func rotateCounterClockwise() -> Bool {
        guard let current = previewImage else { return false }
        return autoreleasepool {
            let rotated = rotateImageSafely(current, clockwise: false)
            guard let jpegData = rotated.jpegData(compressionQuality: 0.88) else { return false }
            let url = photoStorageURL()
            do {
                try jpegData.write(to: url, options: .atomic)
                self.cachedPreview = rotated
                self.imagePath = url.path
                return true
            } catch {
                return false
            }
        }
    }

    func clearPhoto() {
        if let imagePath {
            try? FileManager.default.removeItem(atPath: imagePath)
        }
        self.cachedPreview = nil
        self.imagePath = nil
        self.isEnabled = false
    }

    private func syncRuntimeOverride() {
        let defaults = UserDefaults.standard
        if isEnabled, let imagePath, FileManager.default.fileExists(atPath: imagePath) {
            defaults.set(imagePath, forKey: Keys.imagePath)
            setenv("KERNARIUM_VIRTUAL_CAMERA_IMAGE", imagePath, 1)
        } else {
            defaults.removeObject(forKey: Keys.imagePath)
            unsetenv("KERNARIUM_VIRTUAL_CAMERA_IMAGE")
        }
    }

    private func photoStorageURL() -> URL {
        let base = FileManager.default.urls(for: .applicationSupportDirectory, in: .userDomainMask).first
            ?? FileManager.default.temporaryDirectory
        return base.appendingPathComponent("VirtualCamera/virtual_camera_photo.jpg")
    }

    private func downsampleIfNeeded(_ image: UIImage, maxDimension: CGFloat = 1920.0) -> UIImage {
        let size = image.size
        let maxSide = max(size.width, size.height)
        guard maxSide > maxDimension else { return image }
        let ratio = maxDimension / maxSide
        let targetSize = CGSize(width: max(1.0, floor(size.width * ratio)), height: max(1.0, floor(size.height * ratio)))
        let format = UIGraphicsImageRendererFormat()
        format.scale = 1.0
        format.opaque = true
        return UIGraphicsImageRenderer(size: targetSize, format: format).image { _ in
            image.draw(in: CGRect(origin: .zero, size: targetSize))
        }
    }

    private func normalizeOrientation(_ image: UIImage) -> UIImage {
        let downsampled = downsampleIfNeeded(image, maxDimension: 1920.0)
        if downsampled.imageOrientation == .up { return downsampled }
        let format = UIGraphicsImageRendererFormat()
        format.scale = 1.0
        format.opaque = true
        return UIGraphicsImageRenderer(size: downsampled.size, format: format).image { _ in
            downsampled.draw(in: CGRect(origin: .zero, size: downsampled.size))
        }
    }

    private func rotateImageSafely(_ image: UIImage, clockwise: Bool) -> UIImage {
        let prepared = downsampleIfNeeded(image, maxDimension: 1920.0)
        let newSize = CGSize(width: prepared.size.height, height: prepared.size.width)
        let radians: CGFloat = clockwise ? (.pi / 2.0) : (-.pi / 2.0)

        let format = UIGraphicsImageRendererFormat()
        format.scale = 1.0
        format.opaque = true

        let renderer = UIGraphicsImageRenderer(size: newSize, format: format)
        return renderer.image { context in
            let cgContext = context.cgContext
            cgContext.translateBy(x: newSize.width / 2.0, y: newSize.height / 2.0)
            cgContext.rotate(by: radians)
            prepared.draw(in: CGRect(
                x: -prepared.size.width / 2.0,
                y: -prepared.size.height / 2.0,
                width: prepared.size.width,
                height: prepared.size.height
            ))
        }
    }
}

// MARK: - Settings Section (Shared between Home & In-Session Settings)

enum CoordinateInputType: String, CaseIterable, Identifiable {
    case wgs84 = "GPS标准 (WGS-84)"
    case gcj02 = "高德/腾讯 (GCJ-02)"
    case bd09 = "百度坐标 (BD-09)"

    var id: String { rawValue }
}

struct VirtualGpsCameraSection: View {
    @State private var locationStore = VirtualLocationStore.shared
    @State private var cameraStore = VirtualCameraStore.shared
    @State private var selectedPhotoItem: PhotosPickerItem?

    @State private var coordType: CoordinateInputType = .gcj02
    @State private var latText: String = ""
    @State private var lonText: String = ""
    @State private var appliedMessage: String = ""
    @State private var isRotating: Bool = false

    var body: some View {
        Section {
            Toggle(isOn: $locationStore.isEnabled) {
                Label("虚拟定位 (GPS)", systemImage: "location.viewfinder")
            }

            if locationStore.isEnabled {
                Picker("坐标系", selection: $coordType) {
                    ForEach(CoordinateInputType.allCases) { type in
                        Text(type.rawValue).tag(type)
                    }
                }
                .pickerStyle(.menu)

                HStack {
                    Text("纬度")
                        .frame(width: 45, alignment: .leading)
                    TextField("例如: 39.9087", text: $latText)
                        .keyboardType(.numbersAndPunctuation)
                        .autocorrectionDisabled()
                        .textInputAutocapitalization(.never)
                }

                HStack {
                    Text("经度")
                        .frame(width: 45, alignment: .leading)
                    TextField("例如: 116.3975", text: $lonText)
                        .keyboardType(.numbersAndPunctuation)
                        .autocorrectionDisabled()
                        .textInputAutocapitalization(.never)
                }

                HStack {
                    Button("应用此坐标") {
                        applyCoordinates()
                    }
                    .buttonStyle(.borderedProminent)

                    Spacer()

                    if !appliedMessage.isEmpty {
                        Text(appliedMessage)
                            .font(.caption)
                            .foregroundStyle(.green)
                    } else {
                        Text(String(format: "当前WGS: %.4f, %.4f", locationStore.latitude, locationStore.longitude))
                            .font(.caption)
                            .foregroundStyle(.secondary)
                    }
                }
            }

            Toggle(isOn: $cameraStore.isEnabled) {
                Label("虚拟相机（模拟拍照）", systemImage: "photo.on.rectangle")
            }
            .disabled(cameraStore.imagePath == nil)

            PhotosPicker(selection: $selectedPhotoItem, matching: .images) {
                HStack {
                    Text(cameraStore.imagePath == nil ? "从相册选择虚拟拍照图片" : "更换虚拟拍照图片")
                    Spacer()
                    if let uiImage = cameraStore.previewImage {
                        Image(uiImage: uiImage)
                            .resizable()
                            .scaledToFill()
                            .frame(width: 40, height: 40)
                            .clipShape(RoundedRectangle(cornerRadius: 6))
                    }
                }
            }

            if cameraStore.previewImage != nil {
                VStack(alignment: .leading, spacing: 8) {
                    Text("旋转照片（解决拍照被自动翻转90度问题）：")
                        .font(.caption)
                        .foregroundStyle(.secondary)

                    HStack(spacing: 12) {
                        Button {
                            guard !isRotating else { return }
                            isRotating = true
                            Task {
                                defer { isRotating = false }
                                if cameraStore.rotateClockwise() {
                                    appliedMessage = "已顺时针旋转90°"
                                }
                            }
                        } label: {
                            Label("顺时针90°", systemImage: "rotate.right")
                        }
                        .buttonStyle(.bordered)
                        .disabled(isRotating)

                        Button {
                            guard !isRotating else { return }
                            isRotating = true
                            Task {
                                defer { isRotating = false }
                                if cameraStore.rotateCounterClockwise() {
                                    appliedMessage = "已逆时针旋转90°"
                                }
                            }
                        } label: {
                            Label("逆时针90°", systemImage: "rotate.left")
                        }
                        .buttonStyle(.bordered)
                        .disabled(isRotating)
                    }
                }
                .padding(.vertical, 4)

                Button("清除虚拟图片", role: .destructive) {
                    cameraStore.clearPhoto()
                    selectedPhotoItem = nil
                }
            }
        } header: {
            Text("虚拟定位与虚拟相机")
        } footer: {
            Text("【虚拟定位】：直接输入坐标即可生效，无需打开地图。<br/>【虚拟相机】：如果 App 拍照发现照片被旋转了90度，请点击上方「顺时针/逆时针90°」校正方向。")
        }
        .onAppear {
            syncInitialCoordinates()
        }
        .onChange(of: selectedPhotoItem) { _, newItem in
            guard let newItem else { return }
            Task {
                if let data = try? await newItem.loadTransferable(type: Data.self) {
                    _ = cameraStore.savePhotoData(data)
                }
            }
        }
    }

    private func syncInitialCoordinates() {
        switch coordType {
        case .wgs84:
            latText = String(format: "%.6f", locationStore.latitude)
            lonText = String(format: "%.6f", locationStore.longitude)
        case .gcj02:
            let gcj = CoordinateTransform.wgs84ToGcj02(latitude: locationStore.latitude, longitude: locationStore.longitude)
            latText = String(format: "%.6f", gcj.latitude)
            lonText = String(format: "%.6f", gcj.longitude)
        case .bd09:
            let bd = CoordinateTransform.wgs84ToBd09(latitude: locationStore.latitude, longitude: locationStore.longitude)
            latText = String(format: "%.6f", bd.latitude)
            lonText = String(format: "%.6f", bd.longitude)
        }
    }

    private func applyCoordinates() {
        guard let lat = Double(latText.trimmingCharacters(in: .whitespacesAndNewlines)),
              let lon = Double(lonText.trimmingCharacters(in: .whitespacesAndNewlines)) else {
            appliedMessage = "坐标格式错误"
            return
        }

        switch coordType {
        case .wgs84:
            locationStore.setWgs84Coordinate(latitude: lat, longitude: lon)
        case .gcj02:
            locationStore.setGcj02Coordinate(latitude: lat, longitude: lon)
        case .bd09:
            locationStore.setBaiduCoordinate(latitude: lat, longitude: lon)
        }
        appliedMessage = "坐标已生效！"
    }
}
