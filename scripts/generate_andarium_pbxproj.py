#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Generate a compatible project.pbxproj for Andarium/Andarium.xcodeproj so that
Xcode 26.6 (which does not support the JSON project format project.xcproj)
can read, compile, and package the Andarium target directly.
"""

import os
from pathlib import Path

PBXPROJ_CONTENT = """// !$*UTF8*$!
{
	archiveVersion = 1;
	classes = {
	};
	objectVersion = 77;
	objects = {

/* Begin PBXBuildFile section */
		C10000000000000000000005 /* MesaEGL.xcframework in Embed Frameworks */ = {isa = PBXBuildFile; fileRef = A10000000000000000000012 /* MesaEGL.xcframework */; settings = {ATTRIBUTES = (CodeSignOnCopy, RemoveHeadersOnCopy, ); }; };
		C10000000000000000000006 /* MesaGallium.xcframework in Embed Frameworks */ = {isa = PBXBuildFile; fileRef = A10000000000000000000013 /* MesaGallium.xcframework */; settings = {ATTRIBUTES = (CodeSignOnCopy, RemoveHeadersOnCopy, ); }; };
		C10000000000000000000008 /* KRuntime_Android_6_18_4K.xcframework in Embed Frameworks */ = {isa = PBXBuildFile; fileRef = A10000000000000000000015 /* KRuntime_Android_6_18_4K.xcframework */; settings = {ATTRIBUTES = (CodeSignOnCopy, RemoveHeadersOnCopy, ); }; };
		B20000000000000000000001 /* AndariumCore in Frameworks */ = {isa = PBXBuildFile; productRef = B20000000000000000000003 /* AndariumCore */; };
		B20000000000000000000004 /* AndariumCore in Frameworks */ = {isa = PBXBuildFile; productRef = B20000000000000000000003 /* AndariumCore */; };
		B20000000000000000000005 /* AndariumCore in Frameworks */ = {isa = PBXBuildFile; productRef = B20000000000000000000003 /* AndariumCore */; };
		B20000000000000000000011 /* GuestHostCore in Frameworks */ = {isa = PBXBuildFile; productRef = B20000000000000000000013 /* GuestHostCore */; };
		B20000000000000000000014 /* GuestHostCore in Frameworks */ = {isa = PBXBuildFile; productRef = B20000000000000000000013 /* GuestHostCore */; };
		B20000000000000000000015 /* GuestHostCore in Frameworks */ = {isa = PBXBuildFile; productRef = B20000000000000000000013 /* GuestHostCore */; };
		C10000000000000000000001 /* PrivacyInfo.xcprivacy in Resources */ = {isa = PBXBuildFile; fileRef = D10000000000000000000001 /* PrivacyInfo.xcprivacy */; };
		C10000000000000000000002 /* andarium-system in Resources */ = {isa = PBXBuildFile; fileRef = D10000000000000000000002 /* andarium-system */; };
/* End PBXBuildFile section */

/* Begin PBXContainerItemProxy section */
		8AF5E8DF302C966400B19616 /* PBXContainerItemProxy */ = {
			isa = PBXContainerItemProxy;
			containerPortal = 8AF5E8C7302C966200B19616 /* Project object */;
			proxyType = 1;
			remoteGlobalIDString = A10000000000000000000007;
			remoteInfo = Andarium;
		};
		8AF5E8E9302C966400B19616 /* PBXContainerItemProxy */ = {
			isa = PBXContainerItemProxy;
			containerPortal = 8AF5E8C7302C966200B19616 /* Project object */;
			proxyType = 1;
			remoteGlobalIDString = A10000000000000000000007;
			remoteInfo = Andarium;
		};
		8AF5E8EA302C966400B19616 /* PBXContainerItemProxy */ = {
			isa = PBXContainerItemProxy;
			containerPortal = 8AF5E8C7302C966200B19616 /* Project object */;
			proxyType = 1;
			remoteGlobalIDString = A10000000000000000000006;
			remoteInfo = AndariumPreview;
		};
/* End PBXContainerItemProxy section */

/* Begin PBXCopyFilesBuildPhase section */
		A10000000000000000000020 /* Embed Frameworks */ = {
			isa = PBXCopyFilesBuildPhase;
			buildActionMask = 2147483647;
			dstPath = "";
			dstSubfolderSpec = 10;
			files = (
				C10000000000000000000008 /* KRuntime_Android_6_18_4K.xcframework in Embed Frameworks */,
				C10000000000000000000005 /* MesaEGL.xcframework in Embed Frameworks */,
				C10000000000000000000006 /* MesaGallium.xcframework in Embed Frameworks */,
			);
			name = "Embed Frameworks";
			runOnlyForDeploymentPostprocessing = 0;
		};
/* End PBXCopyFilesBuildPhase section */

/* Begin PBXFileReference section */
		2B57E994CA98B64648047DE5 /* Andarium.app */ = {isa = PBXFileReference; explicitFileType = wrapper.application; includeInIndex = 0; path = Andarium.app; sourceTree = BUILT_PRODUCTS_DIR; };
		F7B7BE3141FE6623A0E4497E /* AndariumPreview.app */ = {isa = PBXFileReference; explicitFileType = wrapper.application; includeInIndex = 0; path = AndariumPreview.app; sourceTree = BUILT_PRODUCTS_DIR; };
		AE75CA0B879FBA6ECC773C6A /* AndariumTests.xctest */ = {isa = PBXFileReference; explicitFileType = wrapper.cfbundle; includeInIndex = 0; path = AndariumTests.xctest; sourceTree = BUILT_PRODUCTS_DIR; };
		4D6B3E8A1C5F7092A3B4C5D6 /* AndariumUITests.xctest */ = {isa = PBXFileReference; explicitFileType = wrapper.cfbundle; includeInIndex = 0; path = AndariumUITests.xctest; sourceTree = BUILT_PRODUCTS_DIR; };
		C4E1A7D20B9F38E65A1D7C40 /* AndariumPreviewUITests.xctest */ = {isa = PBXFileReference; explicitFileType = wrapper.cfbundle; includeInIndex = 0; path = AndariumPreviewUITests.xctest; sourceTree = BUILT_PRODUCTS_DIR; };
		A10000000000000000000012 /* MesaEGL.xcframework */ = {isa = PBXFileReference; lastKnownFileType = wrapper.xcframework; name = MesaEGL.xcframework; path = "../.build/kernarium-xcframeworks/MesaEGL.xcframework"; sourceTree = SOURCE_ROOT; };
		A10000000000000000000013 /* MesaGallium.xcframework */ = {isa = PBXFileReference; lastKnownFileType = wrapper.xcframework; name = MesaGallium.xcframework; path = "../.build/kernarium-xcframeworks/MesaGallium.xcframework"; sourceTree = SOURCE_ROOT; };
		A10000000000000000000015 /* KRuntime_Android_6_18_4K.xcframework */ = {isa = PBXFileReference; lastKnownFileType = wrapper.xcframework; name = KRuntime_Android_6_18_4K.xcframework; path = "../.build/kernarium-xcframeworks/KRuntime_Android_6_18_4K.xcframework"; sourceTree = SOURCE_ROOT; };
		A10000000000000000000019 /* KosmicKrisp.xcframework */ = {isa = PBXFileReference; lastKnownFileType = wrapper.xcframework; name = KosmicKrisp.xcframework; path = "../.build/kernarium-xcframeworks/KosmicKrisp.xcframework"; sourceTree = SOURCE_ROOT; };
		D10000000000000000000001 /* PrivacyInfo.xcprivacy */ = {isa = PBXFileReference; lastKnownFileType = text.xml; path = PrivacyInfo.xcprivacy; sourceTree = "<group>"; };
		D10000000000000000000002 /* andarium-system */ = {isa = PBXFileReference; lastKnownFileType = folder; name = "andarium-system"; path = "../.build/andarium-system"; sourceTree = SOURCE_ROOT; };
		D40000000000000000000010 /* Andarium.xcconfig */ = {isa = PBXFileReference; lastKnownFileType = text.xcconfig; path = Andarium.xcconfig; sourceTree = "<group>"; };
		D40000000000000000000011 /* Andarium.entitlements */ = {isa = PBXFileReference; lastKnownFileType = text.plist.entitlements; path = Andarium.entitlements; sourceTree = "<group>"; };
		D40000000000000000000012 /* Andarium-Bridging-Header.h */ = {isa = PBXFileReference; lastKnownFileType = sourcecode.c.h; path = "Andarium-Bridging-Header.h"; sourceTree = "<group>"; };
		D40000000000000000000013 /* Info.plist */ = {isa = PBXFileReference; lastKnownFileType = text.plist.xml; path = Info.plist; sourceTree = "<group>"; };
/* End PBXFileReference section */

/* Begin PBXFileSystemSynchronizedRootGroup section */
		E10000000000000000000001 /* Shared */ = {
			isa = PBXFileSystemSynchronizedRootGroup;
			path = Andarium/Shared;
			sourceTree = "<group>";
		};
		E10000000000000000000002 /* Live */ = {
			isa = PBXFileSystemSynchronizedRootGroup;
			path = Andarium/Live;
			sourceTree = "<group>";
		};
		E10000000000000000000003 /* Preview */ = {
			isa = PBXFileSystemSynchronizedRootGroup;
			path = Andarium/Preview;
			sourceTree = "<group>";
		};
		E10000000000000000000004 /* GuestHost */ = {
			isa = PBXFileSystemSynchronizedRootGroup;
			path = ../GuestHost/Sources;
			sourceTree = "<group>";
		};
		E10000000000000000000005 /* Localization */ = {
			isa = PBXFileSystemSynchronizedRootGroup;
			path = Localization;
			sourceTree = "<group>";
		};
		E10000000000000000000006 /* AndariumTests */ = {
			isa = PBXFileSystemSynchronizedRootGroup;
			path = AndariumTests;
			sourceTree = "<group>";
		};
		E10000000000000000000007 /* AndariumUITests */ = {
			isa = PBXFileSystemSynchronizedRootGroup;
			path = AndariumUITests;
			sourceTree = "<group>";
		};
		E10000000000000000000008 /* AndariumPreviewUITests */ = {
			isa = PBXFileSystemSynchronizedRootGroup;
			path = AndariumPreviewUITests;
			sourceTree = "<group>";
		};
/* End PBXFileSystemSynchronizedRootGroup section */

/* Begin PBXFrameworksBuildPhase section */
		F10000000000000000000001 /* Frameworks */ = {
			isa = PBXFrameworksBuildPhase;
			buildActionMask = 2147483647;
			files = (
				B20000000000000000000001 /* AndariumCore in Frameworks */,
				B20000000000000000000011 /* GuestHostCore in Frameworks */,
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
		F10000000000000000000002 /* Frameworks */ = {
			isa = PBXFrameworksBuildPhase;
			buildActionMask = 2147483647;
			files = (
				B20000000000000000000004 /* AndariumCore in Frameworks */,
				B20000000000000000000014 /* GuestHostCore in Frameworks */,
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
		F10000000000000000000003 /* Frameworks */ = {
			isa = PBXFrameworksBuildPhase;
			buildActionMask = 2147483647;
			files = (
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
		F10000000000000000000004 /* Frameworks */ = {
			isa = PBXFrameworksBuildPhase;
			buildActionMask = 2147483647;
			files = (
				B20000000000000000000005 /* AndariumCore in Frameworks */,
				B20000000000000000000015 /* GuestHostCore in Frameworks */,
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
		F10000000000000000000005 /* Frameworks */ = {
			isa = PBXFrameworksBuildPhase;
			buildActionMask = 2147483647;
			files = (
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
/* End PBXFrameworksBuildPhase section */

/* Begin PBXGroup section */
		8AF5E8C6302C966200B19616 = {
			isa = PBXGroup;
			children = (
				E10000000000000000000001 /* Shared */,
				E10000000000000000000002 /* Live */,
				E10000000000000000000003 /* Preview */,
				E10000000000000000000004 /* GuestHost */,
				D40000000000000000000020 /* Config */,
				E10000000000000000000005 /* Localization */,
				E10000000000000000000006 /* AndariumTests */,
				E10000000000000000000007 /* AndariumUITests */,
				E10000000000000000000008 /* AndariumPreviewUITests */,
				A10000000000000000000030 /* Frameworks */,
				D10000000000000000000002 /* andarium-system */,
				8AF5E8D0302C966200B19616 /* Products */,
			);
			sourceTree = "<group>";
		};
		8AF5E8D0302C966200B19616 /* Products */ = {
			isa = PBXGroup;
			children = (
				2B57E994CA98B64648047DE5 /* Andarium.app */,
				F7B7BE3141FE6623A0E4497E /* AndariumPreview.app */,
				AE75CA0B879FBA6ECC773C6A /* AndariumTests.xctest */,
				4D6B3E8A1C5F7092A3B4C5D6 /* AndariumUITests.xctest */,
				C4E1A7D20B9F38E65A1D7C40 /* AndariumPreviewUITests.xctest */,
			);
			name = Products;
			sourceTree = "<group>";
		};
		A10000000000000000000030 /* Frameworks */ = {
			isa = PBXGroup;
			children = (
				A10000000000000000000015 /* KRuntime_Android_6_18_4K.xcframework */,
				A10000000000000000000012 /* MesaEGL.xcframework */,
				A10000000000000000000013 /* MesaGallium.xcframework */,
				A10000000000000000000019 /* KosmicKrisp.xcframework */,
			);
			name = Frameworks;
			sourceTree = "<group>";
		};
		D40000000000000000000020 /* Config */ = {
			isa = PBXGroup;
			children = (
				D40000000000000000000010 /* Andarium.xcconfig */,
				D40000000000000000000011 /* Andarium.entitlements */,
				D40000000000000000000012 /* Andarium-Bridging-Header.h */,
				D40000000000000000000013 /* Info.plist */,
				D10000000000000000000001 /* PrivacyInfo.xcprivacy */,
			);
			name = Config;
			path = Config;
			sourceTree = "<group>";
		};
/* End PBXGroup section */

/* Begin PBXNativeTarget section */
		A10000000000000000000007 /* Andarium */ = {
			isa = PBXNativeTarget;
			buildConfigurationList = F20000000000000000000001 /* Build configuration list for PBXNativeTarget "Andarium" */;
			buildPhases = (
				A10000000000000000000041 /* Check Mac run location */,
				A10000000000000000000042 /* Check developer artwork inputs */,
				A10000000000000000000043 /* Check document pickers */,
				F30000000000000000000001 /* Sources */,
				F10000000000000000000001 /* Frameworks */,
				F40000000000000000000001 /* Resources */,
				A10000000000000000000020 /* Embed Frameworks */,
				A10000000000000000000040 /* Embed KosmicKrisp (device only) */,
				A10000000000000000000044 /* Embed UmlArm64Aot (when packaged) */,
				A10000000000000000000045 /* Check embedded artifacts */,
			);
			buildRules = (
			);
			dependencies = (
			);
			fileSystemSynchronizedGroups = (
				E10000000000000000000001 /* Shared */,
				E10000000000000000000002 /* Live */,
				E10000000000000000000004 /* GuestHost */,
				E10000000000000000000005 /* Localization */,
			);
			name = Andarium;
			packageProductDependencies = (
				B20000000000000000000003 /* AndariumCore */,
				B20000000000000000000013 /* GuestHostCore */,
			);
			productName = Andarium;
			productReference = 2B57E994CA98B64648047DE5 /* Andarium.app */;
			productType = "com.apple.product-type.application";
		};
		A10000000000000000000008 /* AndariumTests */ = {
			isa = PBXNativeTarget;
			buildConfigurationList = F20000000000000000000004 /* Build configuration list for PBXNativeTarget "AndariumTests" */;
			buildPhases = (
				F30000000000000000000002 /* Sources */,
				F10000000000000000000002 /* Frameworks */,
				F40000000000000000000002 /* Resources */,
			);
			buildRules = (
			);
			dependencies = (
				8AF5E8E0302C966400B19616 /* PBXTargetDependency */,
			);
			fileSystemSynchronizedGroups = (
				E10000000000000000000006 /* AndariumTests */,
			);
			name = AndariumTests;
			packageProductDependencies = (
				B20000000000000000000003 /* AndariumCore */,
				B20000000000000000000013 /* GuestHostCore */,
			);
			productName = AndariumTests;
			productReference = AE75CA0B879FBA6ECC773C6A /* AndariumTests.xctest */;
			productType = "com.apple.product-type.bundle.unit-test";
		};
		A10000000000000000000009 /* AndariumUITests */ = {
			isa = PBXNativeTarget;
			buildConfigurationList = F20000000000000000000007 /* Build configuration list for PBXNativeTarget "AndariumUITests" */;
			buildPhases = (
				F30000000000000000000003 /* Sources */,
				F10000000000000000000003 /* Frameworks */,
				F40000000000000000000003 /* Resources */,
			);
			buildRules = (
			);
			dependencies = (
				8AF5E8E1302C966400B19616 /* PBXTargetDependency */,
			);
			fileSystemSynchronizedGroups = (
				E10000000000000000000007 /* AndariumUITests */,
			);
			name = AndariumUITests;
			packageProductDependencies = (
			);
			productName = AndariumUITests;
			productReference = 4D6B3E8A1C5F7092A3B4C5D6 /* AndariumUITests.xctest */;
			productType = "com.apple.product-type.bundle.ui-testing";
		};
		A10000000000000000000006 /* AndariumPreview */ = {
			isa = PBXNativeTarget;
			buildConfigurationList = F20000000000000000000010 /* Build configuration list for PBXNativeTarget "AndariumPreview" */;
			buildPhases = (
				F30000000000000000000004 /* Sources */,
				F10000000000000000000004 /* Frameworks */,
				F40000000000000000000004 /* Resources */,
			);
			buildRules = (
			);
			dependencies = (
			);
			fileSystemSynchronizedGroups = (
				E10000000000000000000001 /* Shared */,
				E10000000000000000000003 /* Preview */,
				E10000000000000000000005 /* Localization */,
			);
			name = AndariumPreview;
			packageProductDependencies = (
				B20000000000000000000003 /* AndariumCore */,
				B20000000000000000000013 /* GuestHostCore */,
			);
			productName = AndariumPreview;
			productReference = F7B7BE3141FE6623A0E4497E /* AndariumPreview.app */;
			productType = "com.apple.product-type.application";
		};
		A10000000000000000000010 /* AndariumPreviewUITests */ = {
			isa = PBXNativeTarget;
			buildConfigurationList = F20000000000000000000013 /* Build configuration list for PBXNativeTarget "AndariumPreviewUITests" */;
			buildPhases = (
				F30000000000000000000005 /* Sources */,
				F10000000000000000000005 /* Frameworks */,
				F40000000000000000000005 /* Resources */,
			);
			buildRules = (
			);
			dependencies = (
				8AF5E8E2302C966400B19616 /* PBXTargetDependency */,
			);
			fileSystemSynchronizedGroups = (
				E10000000000000000000008 /* AndariumPreviewUITests */,
			);
			name = AndariumPreviewUITests;
			packageProductDependencies = (
			);
			productName = AndariumPreviewUITests;
			productReference = C4E1A7D20B9F38E65A1D7C40 /* AndariumPreviewUITests.xctest */;
			productType = "com.apple.product-type.bundle.ui-testing";
		};
/* End PBXNativeTarget section */

/* Begin PBXProject section */
		8AF5E8C7302C966200B19616 /* Project object */ = {
			isa = PBXProject;
			attributes = {
				BuildIndependentTargetsInParallel = 1;
				LastSwiftUpdateCheck = 2660;
				LastUpgradeCheck = 2660;
				TargetAttributes = {
					A10000000000000000000007 = {
						CreatedOnToolsVersion = 26.6;
						SystemCapabilities = {
							"com.apple.developer.kernel.extended-virtual-addressing" = {
								enabled = 1;
							};
							"com.apple.developer.kernel.increased-memory-limit" = {
								enabled = 1;
							};
						};
					};
					A10000000000000000000008 = {
						CreatedOnToolsVersion = 26.6;
						TestTargetID = A10000000000000000000007;
					};
					A10000000000000000000009 = {
						CreatedOnToolsVersion = 26.6;
						TestTargetID = A10000000000000000000007;
					};
					A10000000000000000000006 = {
						CreatedOnToolsVersion = 26.6;
					};
					A10000000000000000000010 = {
						CreatedOnToolsVersion = 26.6;
						TestTargetID = A10000000000000000000006;
					};
				};
			};
			buildConfigurationList = 8AF5E8CA302C966200B19616 /* Build configuration list for PBXProject "Andarium" */;
			developmentRegion = en;
			hasScannedForEncodings = 0;
			knownRegions = (
				en,
				Base,
				ja,
				"zh-Hans",
				"zh-Hant",
			);
			mainGroup = 8AF5E8C6302C966200B19616;
			minimizedProjectReferenceProxies = 1;
			packageReferences = (
				B20000000000000000000002 /* XCLocalSwiftPackageReference "AndariumCore" */,
				B20000000000000000000012 /* XCLocalSwiftPackageReference "../GuestHost/Core" */,
			);
			preferredProjectObjectVersion = 77;
			projectDirPath = "";
			projectRoot = "";
			targets = (
				A10000000000000000000007 /* Andarium */,
				A10000000000000000000008 /* AndariumTests */,
				A10000000000000000000009 /* AndariumUITests */,
				A10000000000000000000006 /* AndariumPreview */,
				A10000000000000000000010 /* AndariumPreviewUITests */,
			);
		};
/* End PBXProject section */

/* Begin PBXResourcesBuildPhase section */
		F40000000000000000000001 /* Resources */ = {
			isa = PBXResourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
				C10000000000000000000001 /* PrivacyInfo.xcprivacy in Resources */,
				C10000000000000000000002 /* andarium-system in Resources */,
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
		F40000000000000000000002 /* Resources */ = {
			isa = PBXResourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
		F40000000000000000000003 /* Resources */ = {
			isa = PBXResourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
		F40000000000000000000004 /* Resources */ = {
			isa = PBXResourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
		F40000000000000000000005 /* Resources */ = {
			isa = PBXResourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
/* End PBXResourcesBuildPhase section */

/* Begin PBXShellScriptBuildPhase section */
		A10000000000000000000040 /* Embed KosmicKrisp (device only) */ = {
			isa = PBXShellScriptBuildPhase;
			alwaysOutOfDate = 1;
			buildActionMask = 2147483647;
			files = (
			);
			inputFileListPaths = (
			);
			inputPaths = (
			);
			name = "Embed KosmicKrisp (device only)";
			outputFileListPaths = (
			);
			outputPaths = (
			);
			runOnlyForDeploymentPostprocessing = 0;
			shellPath = /bin/sh;
			shellScript = "\\\"$SRCROOT/../Kernarium/scripts/embed-device-framework.sh\\\" \\\"$SRCROOT/../.build/kernarium-xcframeworks/KosmicKrisp.xcframework\\\"\\n";
		};
		A10000000000000000000041 /* Check Mac run location */ = {
			isa = PBXShellScriptBuildPhase;
			alwaysOutOfDate = 1;
			buildActionMask = 2147483647;
			files = (
			);
			inputFileListPaths = (
			);
			inputPaths = (
			);
			name = "Check Mac run location";
			outputFileListPaths = (
			);
			outputPaths = (
			);
			runOnlyForDeploymentPostprocessing = 0;
			shellPath = /bin/sh;
			shellScript = "/usr/bin/env python3 -B \\\"$SRCROOT/../scripts/check-run-location.py\\\"\\n";
		};
		A10000000000000000000042 /* Check developer artwork inputs */ = {
			isa = PBXShellScriptBuildPhase;
			alwaysOutOfDate = 1;
			buildActionMask = 2147483647;
			files = (
			);
			inputFileListPaths = (
			);
			inputPaths = (
			);
			name = "Check developer artwork inputs";
			outputFileListPaths = (
			);
			outputPaths = (
			);
			runOnlyForDeploymentPostprocessing = 0;
			shellPath = /bin/sh;
			shellScript = "need() {\\n  [ -f \\\"$SRCROOT/Config/Local/$1\\\" ] || {\\n    echo \\\"error: $2 needs $1 at Andarium/Config/Local/ (Config/Developer.local.xcconfig.example)\\\" >&2\\n    exit 1\\n  }\\n}\\nif [ \\\"$FOLLOW_X_LOGO_SOURCE\\\" = local ] && [ -n \\\"$FOLLOW_X_HANDLE\\\" ]; then\\n  need x-logo.svg \\\"the X logo\\\"\\nfi\\n";
		};
		A10000000000000000000043 /* Check document pickers */ = {
			isa = PBXShellScriptBuildPhase;
			alwaysOutOfDate = 1;
			buildActionMask = 2147483647;
			files = (
			);
			inputFileListPaths = (
			);
			inputPaths = (
			);
			name = "Check document pickers";
			outputFileListPaths = (
			);
			outputPaths = (
			);
			runOnlyForDeploymentPostprocessing = 0;
			shellPath = /bin/sh;
			shellScript = "/usr/bin/env python3 -B \\\"$SRCROOT/scripts/check-document-pickers.py\\\" \\\"$SRCROOT/Andarium\\\"\\n";
		};
		A10000000000000000000044 /* Embed UmlArm64Aot (when packaged) */ = {
			isa = PBXShellScriptBuildPhase;
			alwaysOutOfDate = 1;
			buildActionMask = 2147483647;
			files = (
			);
			inputFileListPaths = (
			);
			inputPaths = (
			);
			name = "Embed UmlArm64Aot (when packaged)";
			outputFileListPaths = (
			);
			outputPaths = (
			);
			runOnlyForDeploymentPostprocessing = 0;
			shellPath = /bin/sh;
			shellScript = "\\\"$SRCROOT/../Kernarium/scripts/embed-device-framework.sh\\\" --optional \\\"$SRCROOT/../.build/kernarium-xcframeworks/UmlArm64Aot.xcframework\\\"\\n";
		};
		A10000000000000000000045 /* Check embedded artifacts */ = {
			isa = PBXShellScriptBuildPhase;
			alwaysOutOfDate = 1;
			buildActionMask = 2147483647;
			files = (
			);
			inputFileListPaths = (
			);
			inputPaths = (
			);
			name = "Check embedded artifacts";
			outputFileListPaths = (
			);
			outputPaths = (
			);
			runOnlyForDeploymentPostprocessing = 0;
			shellPath = /bin/sh;
			shellScript = "case \\\"$CONFIGURATION\\\" in Release) ;; *) exit 0 ;; esac\\n[ \\\"$ACTION\\\" = install ] || exit 0\\n/usr/bin/env python3 -B \\\"$SRCROOT/../scripts/check-embedded-artifacts.py\\\" --app \\\"$TARGET_BUILD_DIR/$WRAPPER_NAME\\\" --android-release --kernel android --aot --acknowledgements &&\\n/usr/bin/env python3 -B \\\"$SRCROOT/../scripts/check-no-aot-diagnostics.py\\\" \\\"$TARGET_BUILD_DIR/$WRAPPER_NAME\\\" &&\\n/usr/bin/env python3 -B \\\"$SRCROOT/scripts/check-release-archive.py\\\" \\\"$TARGET_BUILD_DIR/$WRAPPER_NAME\\\"\\n";
		};
/* End PBXShellScriptBuildPhase section */

/* Begin PBXSourcesBuildPhase section */
		F30000000000000000000001 /* Sources */ = {
			isa = PBXSourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
		F30000000000000000000002 /* Sources */ = {
			isa = PBXSourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
		F30000000000000000000003 /* Sources */ = {
			isa = PBXSourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
		F30000000000000000000004 /* Sources */ = {
			isa = PBXSourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
		F30000000000000000000005 /* Sources */ = {
			isa = PBXSourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
/* End PBXSourcesBuildPhase section */

/* Begin PBXTargetDependency section */
		8AF5E8E0302C966400B19616 /* PBXTargetDependency */ = {
			isa = PBXTargetDependency;
			target = A10000000000000000000007 /* Andarium */;
			targetProxy = 8AF5E8DF302C966400B19616 /* PBXContainerItemProxy */;
		};
		8AF5E8E1302C966400B19616 /* PBXTargetDependency */ = {
			isa = PBXTargetDependency;
			target = A10000000000000000000007 /* Andarium */;
			targetProxy = 8AF5E8E9302C966400B19616 /* PBXContainerItemProxy */;
		};
		8AF5E8E2302C966400B19616 /* PBXTargetDependency */ = {
			isa = PBXTargetDependency;
			target = A10000000000000000000006 /* AndariumPreview */;
			targetProxy = 8AF5E8EA302C966400B19616 /* PBXContainerItemProxy */;
		};
/* End PBXTargetDependency section */

/* Begin XCBuildConfiguration section */
		8AF5E8F0302C966400B19616 /* Debug */ = {
			isa = XCBuildConfiguration;
			baseConfigurationReference = D40000000000000000000010 /* Andarium.xcconfig */;
			buildSettings = {
				ALWAYS_SEARCH_USER_PATHS = NO;
				ASSETCATALOG_COMPILER_GENERATE_SWIFT_ASSET_SYMBOL_EXTENSIONS = YES;
				CLANG_ANALYZER_NONNULL = YES;
				CLANG_ANALYZER_NUMBER_OBJECT_CONVERSION = YES_AGGRESSIVE;
				CLANG_CXX_LANGUAGE_STANDARD = "gnu++20";
				CLANG_ENABLE_MODULES = YES;
				CLANG_ENABLE_OBJC_ARC = YES;
				CLANG_ENABLE_OBJC_WEAK = YES;
				CLANG_WARN_BLOCK_CAPTURE_AUTORELEASING = YES;
				CLANG_WARN_BOOL_CONVERSION = YES;
				CLANG_WARN_COMMA = YES;
				CLANG_WARN_CONSTANT_CONVERSION = YES;
				CLANG_WARN_DEPRECATED_OBJC_IMPLEMENTATIONS = YES;
				CLANG_WARN_DIRECT_OBJC_ISA_USAGE = YES_ERROR;
				CLANG_WARN_DOCUMENTATION_COMMENTS = YES;
				CLANG_WARN_EMPTY_BODY = YES;
				CLANG_WARN_ENUM_CONVERSION = YES;
				CLANG_WARN_INFINITE_RECURSION = YES;
				CLANG_WARN_INT_CONVERSION = YES;
				CLANG_WARN_NON_LITERAL_NULL_CONVERSION = YES;
				CLANG_WARN_OBJC_IMPLICIT_RETAIN_SELF = YES;
				CLANG_WARN_OBJC_LITERAL_CONVERSION = YES;
				CLANG_WARN_OBJC_ROOT_CLASS = YES_ERROR;
				CLANG_WARN_QUOTED_INCLUDE_IN_FRAMEWORK_HEADER = YES;
				CLANG_WARN_RANGE_LOOP_ANALYSIS = YES;
				CLANG_WARN_STRICT_PROTOTYPES = YES;
				CLANG_WARN_SUSPICIOUS_MOVE = YES;
				CLANG_WARN_UNGUARDED_AVAILABILITY = YES_AGGRESSIVE;
				CLANG_WARN_UNREACHABLE_CODE = YES;
				CLANG_WARN__DUPLICATE_METHOD_MATCH = YES;
				COPY_PHASE_STRIP = NO;
				DEBUG_INFORMATION_FORMAT = dwarf;
				ENABLE_STRICT_OBJC_MSGSEND = YES;
				ENABLE_TESTABILITY = YES;
				ENABLE_USER_SCRIPT_SANDBOXING = YES;
				"EXCLUDED_ARCHS[sdk=iphonesimulator*]" = x86_64;
				GCC_C_LANGUAGE_STANDARD = gnu17;
				GCC_DYNAMIC_NO_PIC = NO;
				GCC_NO_COMMON_BLOCKS = YES;
				GCC_OPTIMIZATION_LEVEL = 0;
				GCC_WARN_64_TO_32_BIT_CONVERSION = YES;
				GCC_WARN_ABOUT_RETURN_TYPE = YES_ERROR;
				GCC_WARN_UNDECLARED_SELECTOR = YES;
				GCC_WARN_UNINITIALIZED_AUTOS = YES_AGGRESSIVE;
				GCC_WARN_UNUSED_FUNCTION = YES;
				GCC_WARN_UNUSED_VARIABLE = YES;
				IPHONEOS_DEPLOYMENT_TARGET = 26.0;
				LOCALIZATION_PREFERS_STRING_CATALOGS = YES;
				MTL_ENABLE_DEBUG_INFO = INCLUDE_SOURCE;
				MTL_FAST_MATH = YES;
				ONLY_ACTIVE_ARCH = YES;
				SDKROOT = iphoneos;
				SUPPORTED_PLATFORMS = "iphoneos iphonesimulator";
				SUPPORTS_MAC_DESIGNED_FOR_IPHONE_IPAD = YES;
				SWIFT_ACTIVE_COMPILATION_CONDITIONS = "DEBUG $(inherited)";
				SWIFT_OPTIMIZATION_LEVEL = "-Onone";
			};
			name = Debug;
		};
		8AF5E8F1302C966400B19616 /* Release */ = {
			isa = XCBuildConfiguration;
			baseConfigurationReference = D40000000000000000000010 /* Andarium.xcconfig */;
			buildSettings = {
				ALWAYS_SEARCH_USER_PATHS = NO;
				ASSETCATALOG_COMPILER_GENERATE_SWIFT_ASSET_SYMBOL_EXTENSIONS = YES;
				CLANG_ANALYZER_NONNULL = YES;
				CLANG_ANALYZER_NUMBER_OBJECT_CONVERSION = YES_AGGRESSIVE;
				CLANG_CXX_LANGUAGE_STANDARD = "gnu++20";
				CLANG_ENABLE_MODULES = YES;
				CLANG_ENABLE_OBJC_ARC = YES;
				CLANG_ENABLE_OBJC_WEAK = YES;
				CLANG_WARN_BLOCK_CAPTURE_AUTORELEASING = YES;
				CLANG_WARN_BOOL_CONVERSION = YES;
				CLANG_WARN_COMMA = YES;
				CLANG_WARN_CONSTANT_CONVERSION = YES;
				CLANG_WARN_DEPRECATED_OBJC_IMPLEMENTATIONS = YES;
				CLANG_WARN_DIRECT_OBJC_ISA_USAGE = YES_ERROR;
				CLANG_WARN_DOCUMENTATION_COMMENTS = YES;
				CLANG_WARN_EMPTY_BODY = YES;
				CLANG_WARN_ENUM_CONVERSION = YES;
				CLANG_WARN_INFINITE_RECURSION = YES;
				CLANG_WARN_INT_CONVERSION = YES;
				CLANG_WARN_NON_LITERAL_NULL_CONVERSION = YES;
				CLANG_WARN_OBJC_IMPLICIT_RETAIN_SELF = YES;
				CLANG_WARN_OBJC_LITERAL_CONVERSION = YES;
				CLANG_WARN_OBJC_ROOT_CLASS = YES_ERROR;
				CLANG_WARN_QUOTED_INCLUDE_IN_FRAMEWORK_HEADER = YES;
				CLANG_WARN_RANGE_LOOP_ANALYSIS = YES;
				CLANG_WARN_STRICT_PROTOTYPES = YES;
				CLANG_WARN_SUSPICIOUS_MOVE = YES;
				CLANG_WARN_UNGUARDED_AVAILABILITY = YES_AGGRESSIVE;
				CLANG_WARN_UNREACHABLE_CODE = YES;
				CLANG_WARN__DUPLICATE_METHOD_MATCH = YES;
				COPY_PHASE_STRIP = NO;
				DEBUG_INFORMATION_FORMAT = "dwarf-with-dsym";
				ENABLE_NS_ASSERTIONS = NO;
				ENABLE_STRICT_OBJC_MSGSEND = YES;
				ENABLE_USER_SCRIPT_SANDBOXING = YES;
				"EXCLUDED_ARCHS[sdk=iphonesimulator*]" = x86_64;
				GCC_C_LANGUAGE_STANDARD = gnu17;
				GCC_DYNAMIC_NO_PIC = NO;
				GCC_NO_COMMON_BLOCKS = YES;
				GCC_WARN_64_TO_32_BIT_CONVERSION = YES;
				GCC_WARN_ABOUT_RETURN_TYPE = YES_ERROR;
				GCC_WARN_UNDECLARED_SELECTOR = YES;
				GCC_WARN_UNINITIALIZED_AUTOS = YES_AGGRESSIVE;
				GCC_WARN_UNUSED_FUNCTION = YES;
				GCC_WARN_UNUSED_VARIABLE = YES;
				IPHONEOS_DEPLOYMENT_TARGET = 26.0;
				LOCALIZATION_PREFERS_STRING_CATALOGS = YES;
				MTL_ENABLE_DEBUG_INFO = NO;
				MTL_FAST_MATH = YES;
				SDKROOT = iphoneos;
				SUPPORTED_PLATFORMS = "iphoneos iphonesimulator";
				SUPPORTS_MAC_DESIGNED_FOR_IPHONE_IPAD = YES;
				SWIFT_COMPILATION_MODE = wholemodule;
				VALIDATE_PRODUCT = YES;
			};
			name = Release;
		};
		F20000000000000000000002 /* Debug */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				ASSETCATALOG_COMPILER_APPICON_NAME = DuskJade;
				ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME = AccentColor;
				CODE_SIGN_ENTITLEMENTS = Config/Andarium.entitlements;
				CODE_SIGN_STYLE = Automatic;
				CURRENT_PROJECT_VERSION = 19;
				ENABLE_PREVIEWS = YES;
				ENABLE_USER_SCRIPT_SANDBOXING = NO;
				FRAMEWORK_SEARCH_PATHS = (
					"$(inherited)",
					"$(SRCROOT)/../.build/kernarium-xcframeworks",
				);
				GENERATE_INFOPLIST_FILE = YES;
				INFOPLIST_FILE = Config/Info.plist;
				INFOPLIST_KEY_CFBundleDisplayName = Andarium;
				INFOPLIST_KEY_NSBluetoothAlwaysUsageDescription = "Andarium uses Bluetooth only when you turn on Bluetooth LE, so that apps in the virtual machine can use it.";
				INFOPLIST_KEY_NSCameraUsageDescription = "Andarium uses the camera only when you turn on Camera, so that apps in the virtual machine can use it.";
				INFOPLIST_KEY_NSLocalNetworkUsageDescription = "Apps running in Andarium use this to connect to devices on your local network, such as printers, media servers and computers, and ADB over network uses it to let a computer on your network connect to Andarium. Internet access doesn't need it.";
				INFOPLIST_KEY_NSLocationWhenInUseUsageDescription = "Andarium shares this device's location only when you turn on Location, so that apps in the virtual machine can use it.";
				INFOPLIST_KEY_NSMicrophoneUsageDescription = "Andarium records from the microphone only when you turn on Microphone, so that apps in the virtual machine can use it.";
				INFOPLIST_KEY_UIApplicationSceneManifest_Generation = NO;
				INFOPLIST_KEY_UIApplicationSupportsIndirectInputEvents = YES;
				INFOPLIST_KEY_UILaunchScreen_Generation = YES;
				INFOPLIST_KEY_UISupportedInterfaceOrientations_iPad = "UIInterfaceOrientationPortrait UIInterfaceOrientationPortraitUpsideDown UIInterfaceOrientationLandscapeLeft UIInterfaceOrientationLandscapeRight";
				INFOPLIST_KEY_UISupportedInterfaceOrientations_iPhone = UIInterfaceOrientationPortrait;
				INFOPLIST_OTHER_PREPROCESSOR_FLAGS = "-traditional -undef";
				INFOPLIST_PREPROCESS = YES;
				INFOPLIST_PREPROCESSOR_DEFINITIONS = "$(FEEDBACK_PLIST_DEFINITION) $(FOLLOW_X_PLIST_DEFINITION) $(UPDATE_PLIST_DEFINITION)";
				LD_RUNPATH_SEARCH_PATHS = (
					"$(inherited)",
					"@executable_path/Frameworks",
				);
				MARKETING_VERSION = 1.2;
				PRODUCT_BUNDLE_IDENTIFIER = com.imxieyi.andarium;
				PRODUCT_NAME = "$(TARGET_NAME)";
				SUPPORTED_PLATFORMS = "iphoneos iphonesimulator";
				SUPPORTS_MACCATALYST = NO;
				SUPPORTS_MAC_DESIGNED_FOR_IPHONE_IPAD = YES;
				SWIFT_APPROACHABLE_CONCURRENCY = YES;
				SWIFT_DEFAULT_ACTOR_ISOLATION = MainActor;
				SWIFT_EMIT_LOC_STRINGS = YES;
				SWIFT_OBJC_BRIDGING_HEADER = "Config/Andarium-Bridging-Header.h";
				SWIFT_UPCOMING_FEATURE_MEMBER_IMPORT_VISIBILITY = YES;
				SWIFT_VERSION = 5.0;
				TARGETED_DEVICE_FAMILY = "1,2";
			};
			name = Debug;
		};
		F20000000000000000000003 /* Release */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				ASSETCATALOG_COMPILER_APPICON_NAME = DuskJade;
				ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME = AccentColor;
				CODE_SIGN_ENTITLEMENTS = Config/Andarium.entitlements;
				CODE_SIGN_STYLE = Automatic;
				CURRENT_PROJECT_VERSION = 19;
				ENABLE_PREVIEWS = YES;
				ENABLE_USER_SCRIPT_SANDBOXING = NO;
				FRAMEWORK_SEARCH_PATHS = (
					"$(inherited)",
					"$(SRCROOT)/../.build/kernarium-xcframeworks",
				);
				GENERATE_INFOPLIST_FILE = YES;
				INFOPLIST_FILE = Config/Info.plist;
				INFOPLIST_KEY_CFBundleDisplayName = Andarium;
				INFOPLIST_KEY_NSBluetoothAlwaysUsageDescription = "Andarium uses Bluetooth only when you turn on Bluetooth LE, so that apps in the virtual machine can use it.";
				INFOPLIST_KEY_NSCameraUsageDescription = "Andarium uses the camera only when you turn on Camera, so that apps in the virtual machine can use it.";
				INFOPLIST_KEY_NSLocalNetworkUsageDescription = "Apps running in Andarium use this to connect to devices on your local network, such as printers, media servers and computers, and ADB over network uses it to let a computer on your network connect to Andarium. Internet access doesn't need it.";
				INFOPLIST_KEY_NSLocationWhenInUseUsageDescription = "Andarium shares this device's location only when you turn on Location, so that apps in the virtual machine can use it.";
				INFOPLIST_KEY_NSMicrophoneUsageDescription = "Andarium records from the microphone only when you turn on Microphone, so that apps in the virtual machine can use it.";
				INFOPLIST_KEY_UIApplicationSceneManifest_Generation = NO;
				INFOPLIST_KEY_UIApplicationSupportsIndirectInputEvents = YES;
				INFOPLIST_KEY_UILaunchScreen_Generation = YES;
				INFOPLIST_KEY_UISupportedInterfaceOrientations_iPad = "UIInterfaceOrientationPortrait UIInterfaceOrientationPortraitUpsideDown UIInterfaceOrientationLandscapeLeft UIInterfaceOrientationLandscapeRight";
				INFOPLIST_KEY_UISupportedInterfaceOrientations_iPhone = UIInterfaceOrientationPortrait;
				INFOPLIST_OTHER_PREPROCESSOR_FLAGS = "-traditional -undef";
				INFOPLIST_PREPROCESS = YES;
				INFOPLIST_PREPROCESSOR_DEFINITIONS = "$(FEEDBACK_PLIST_DEFINITION) $(FOLLOW_X_PLIST_DEFINITION) $(UPDATE_PLIST_DEFINITION)";
				LD_RUNPATH_SEARCH_PATHS = (
					"$(inherited)",
					"@executable_path/Frameworks",
				);
				MARKETING_VERSION = 1.2;
				PRODUCT_BUNDLE_IDENTIFIER = com.imxieyi.andarium;
				PRODUCT_NAME = "$(TARGET_NAME)";
				SUPPORTED_PLATFORMS = "iphoneos iphonesimulator";
				SUPPORTS_MACCATALYST = NO;
				SUPPORTS_MAC_DESIGNED_FOR_IPHONE_IPAD = YES;
				SWIFT_APPROACHABLE_CONCURRENCY = YES;
				SWIFT_DEFAULT_ACTOR_ISOLATION = MainActor;
				SWIFT_EMIT_LOC_STRINGS = YES;
				SWIFT_OBJC_BRIDGING_HEADER = "Config/Andarium-Bridging-Header.h";
				SWIFT_UPCOMING_FEATURE_MEMBER_IMPORT_VISIBILITY = YES;
				SWIFT_VERSION = 5.0;
				TARGETED_DEVICE_FAMILY = "1,2";
			};
			name = Release;
		};
		F20000000000000000000005 /* Debug */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				BUNDLE_LOADER = "$(TEST_HOST)";
				CODE_SIGN_STYLE = Automatic;
				CURRENT_PROJECT_VERSION = 1;
				FRAMEWORK_SEARCH_PATHS = (
					"$(inherited)",
					"$(SRCROOT)/../.build/kernarium-xcframeworks",
				);
				GENERATE_INFOPLIST_FILE = YES;
				INFOPLIST_KEY_NSPrincipalClass = AndariumTestBundle;
				MARKETING_VERSION = 1.2;
				PRODUCT_BUNDLE_IDENTIFIER = com.imxieyi.AndariumTests;
				PRODUCT_NAME = "$(TARGET_NAME)";
				SUPPORTED_PLATFORMS = "iphoneos iphonesimulator";
				SUPPORTS_MAC_DESIGNED_FOR_IPHONE_IPAD = YES;
				SWIFT_APPROACHABLE_CONCURRENCY = YES;
				SWIFT_DEFAULT_ACTOR_ISOLATION = MainActor;
				SWIFT_OBJC_BRIDGING_HEADER = "AndariumTests/AndariumTests-Bridging-Header.h";
				SWIFT_UPCOMING_FEATURE_MEMBER_IMPORT_VISIBILITY = YES;
				SWIFT_VERSION = 5.0;
				TARGETED_DEVICE_FAMILY = "1,2";
				TEST_HOST = "$(BUILT_PRODUCTS_DIR)/Andarium.app/$(BUNDLE_EXECUTABLE_FOLDER_PATH)/Andarium";
			};
			name = Debug;
		};
		F20000000000000000000006 /* Release */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				BUNDLE_LOADER = "$(TEST_HOST)";
				CODE_SIGN_STYLE = Automatic;
				CURRENT_PROJECT_VERSION = 1;
				FRAMEWORK_SEARCH_PATHS = (
					"$(inherited)",
					"$(SRCROOT)/../.build/kernarium-xcframeworks",
				);
				GENERATE_INFOPLIST_FILE = YES;
				INFOPLIST_KEY_NSPrincipalClass = AndariumTestBundle;
				MARKETING_VERSION = 1.2;
				PRODUCT_BUNDLE_IDENTIFIER = com.imxieyi.AndariumTests;
				PRODUCT_NAME = "$(TARGET_NAME)";
				SUPPORTED_PLATFORMS = "iphoneos iphonesimulator";
				SUPPORTS_MAC_DESIGNED_FOR_IPHONE_IPAD = YES;
				SWIFT_APPROACHABLE_CONCURRENCY = YES;
				SWIFT_DEFAULT_ACTOR_ISOLATION = MainActor;
				SWIFT_OBJC_BRIDGING_HEADER = "AndariumTests/AndariumTests-Bridging-Header.h";
				SWIFT_UPCOMING_FEATURE_MEMBER_IMPORT_VISIBILITY = YES;
				SWIFT_VERSION = 5.0;
				TARGETED_DEVICE_FAMILY = "1,2";
				TEST_HOST = "$(BUILT_PRODUCTS_DIR)/Andarium.app/$(BUNDLE_EXECUTABLE_FOLDER_PATH)/Andarium";
			};
			name = Release;
		};
		F20000000000000000000008 /* Debug */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				CODE_SIGN_STYLE = Automatic;
				CURRENT_PROJECT_VERSION = 1;
				GENERATE_INFOPLIST_FILE = YES;
				MARKETING_VERSION = 1.2;
				PRODUCT_BUNDLE_IDENTIFIER = com.imxieyi.AndariumUITests;
				PRODUCT_NAME = "$(TARGET_NAME)";
				SUPPORTED_PLATFORMS = "iphoneos iphonesimulator";
				SWIFT_APPROACHABLE_CONCURRENCY = YES;
				SWIFT_UPCOMING_FEATURE_MEMBER_IMPORT_VISIBILITY = YES;
				SWIFT_VERSION = 5.0;
				TARGETED_DEVICE_FAMILY = "1,2";
				TEST_TARGET_NAME = Andarium;
			};
			name = Debug;
		};
		F20000000000000000000009 /* Release */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				CODE_SIGN_STYLE = Automatic;
				CURRENT_PROJECT_VERSION = 1;
				GENERATE_INFOPLIST_FILE = YES;
				MARKETING_VERSION = 1.2;
				PRODUCT_BUNDLE_IDENTIFIER = com.imxieyi.AndariumUITests;
				PRODUCT_NAME = "$(TARGET_NAME)";
				SUPPORTED_PLATFORMS = "iphoneos iphonesimulator";
				SWIFT_APPROACHABLE_CONCURRENCY = YES;
				SWIFT_UPCOMING_FEATURE_MEMBER_IMPORT_VISIBILITY = YES;
				SWIFT_VERSION = 5.0;
				TARGETED_DEVICE_FAMILY = "1,2";
				TEST_TARGET_NAME = Andarium;
			};
			name = Release;
		};
		F20000000000000000000011 /* Debug */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				ASSETCATALOG_COMPILER_APPICON_NAME = DuskJade;
				ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME = AccentColor;
				CODE_SIGN_STYLE = Automatic;
				CURRENT_PROJECT_VERSION = 1;
				ENABLE_PREVIEWS = YES;
				FEEDBACK_ADDRESS = "";
				FOLLOW_X_HANDLE = "";
				GENERATE_INFOPLIST_FILE = YES;
				INFOPLIST_FILE = Config/Info.plist;
				INFOPLIST_KEY_CFBundleDisplayName = Andarium;
				INFOPLIST_KEY_NSCameraUsageDescription = "Andarium uses the camera only when you turn on Camera, so that apps in the virtual machine can use it.";
				INFOPLIST_KEY_NSLocationWhenInUseUsageDescription = "Andarium shares this device's location only when you turn on Location, so that apps in the virtual machine can use it.";
				INFOPLIST_KEY_NSMicrophoneUsageDescription = "Andarium records from the microphone only when you turn on Microphone, so that apps in the virtual machine can use it.";
				INFOPLIST_KEY_UIApplicationSceneManifest_Generation = NO;
				INFOPLIST_KEY_UIApplicationSupportsIndirectInputEvents = YES;
				INFOPLIST_KEY_UILaunchScreen_Generation = YES;
				INFOPLIST_KEY_UISupportedInterfaceOrientations_iPad = "UIInterfaceOrientationPortrait UIInterfaceOrientationPortraitUpsideDown UIInterfaceOrientationLandscapeLeft UIInterfaceOrientationLandscapeRight";
				INFOPLIST_KEY_UISupportedInterfaceOrientations_iPhone = UIInterfaceOrientationPortrait;
				INFOPLIST_OTHER_PREPROCESSOR_FLAGS = "-traditional -undef";
				INFOPLIST_PREPROCESS = YES;
				INFOPLIST_PREPROCESSOR_DEFINITIONS = "$(FEEDBACK_PLIST_DEFINITION) $(FOLLOW_X_PLIST_DEFINITION) $(UPDATE_PLIST_DEFINITION)";
				LD_RUNPATH_SEARCH_PATHS = (
					"$(inherited)",
					"@executable_path/Frameworks",
				);
				MARKETING_VERSION = 1.2;
				PRODUCT_BUNDLE_IDENTIFIER = com.imxieyi.AndariumPreview;
				PRODUCT_NAME = "$(TARGET_NAME)";
				SUPPORTED_PLATFORMS = iphonesimulator;
				SUPPORTS_MACCATALYST = NO;
				SWIFT_APPROACHABLE_CONCURRENCY = YES;
				SWIFT_DEFAULT_ACTOR_ISOLATION = MainActor;
				SWIFT_EMIT_LOC_STRINGS = YES;
				SWIFT_VERSION = 6.0;
				TARGETED_DEVICE_FAMILY = "1,2";
				UPDATE_SOURCE_HOST = "";
			};
			name = Debug;
		};
		F20000000000000000000012 /* Release */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				ASSETCATALOG_COMPILER_APPICON_NAME = DuskJade;
				ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME = AccentColor;
				CODE_SIGN_STYLE = Automatic;
				CURRENT_PROJECT_VERSION = 1;
				ENABLE_PREVIEWS = YES;
				FEEDBACK_ADDRESS = "";
				FOLLOW_X_HANDLE = "";
				GENERATE_INFOPLIST_FILE = YES;
				INFOPLIST_FILE = Config/Info.plist;
				INFOPLIST_KEY_CFBundleDisplayName = Andarium;
				INFOPLIST_KEY_NSCameraUsageDescription = "Andarium uses the camera only when you turn on Camera, so that apps in the virtual machine can use it.";
				INFOPLIST_KEY_NSLocationWhenInUseUsageDescription = "Andarium shares this device's location only when you turn on Location, so that apps in the virtual machine can use it.";
				INFOPLIST_KEY_NSMicrophoneUsageDescription = "Andarium records from the microphone only when you turn on Microphone, so that apps in the virtual machine can use it.";
				INFOPLIST_KEY_UIApplicationSceneManifest_Generation = NO;
				INFOPLIST_KEY_UIApplicationSupportsIndirectInputEvents = YES;
				INFOPLIST_KEY_UILaunchScreen_Generation = YES;
				INFOPLIST_KEY_UISupportedInterfaceOrientations_iPad = "UIInterfaceOrientationPortrait UIInterfaceOrientationPortraitUpsideDown UIInterfaceOrientationLandscapeLeft UIInterfaceOrientationLandscapeRight";
				INFOPLIST_KEY_UISupportedInterfaceOrientations_iPhone = UIInterfaceOrientationPortrait;
				INFOPLIST_OTHER_PREPROCESSOR_FLAGS = "-traditional -undef";
				INFOPLIST_PREPROCESS = YES;
				INFOPLIST_PREPROCESSOR_DEFINITIONS = "$(FEEDBACK_PLIST_DEFINITION) $(FOLLOW_X_PLIST_DEFINITION) $(UPDATE_PLIST_DEFINITION)";
				LD_RUNPATH_SEARCH_PATHS = (
					"$(inherited)",
					"@executable_path/Frameworks",
				);
				MARKETING_VERSION = 1.2;
				PRODUCT_BUNDLE_IDENTIFIER = com.imxieyi.AndariumPreview;
				PRODUCT_NAME = "$(TARGET_NAME)";
				SUPPORTED_PLATFORMS = iphonesimulator;
				SUPPORTS_MACCATALYST = NO;
				SWIFT_APPROACHABLE_CONCURRENCY = YES;
				SWIFT_DEFAULT_ACTOR_ISOLATION = MainActor;
				SWIFT_EMIT_LOC_STRINGS = YES;
				SWIFT_VERSION = 6.0;
				TARGETED_DEVICE_FAMILY = "1,2";
				UPDATE_SOURCE_HOST = "";
			};
			name = Release;
		};
		F20000000000000000000014 /* Debug */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				CODE_SIGN_STYLE = Automatic;
				CURRENT_PROJECT_VERSION = 1;
				GENERATE_INFOPLIST_FILE = YES;
				MARKETING_VERSION = 1.2;
				PRODUCT_BUNDLE_IDENTIFIER = com.imxieyi.AndariumPreviewUITests;
				PRODUCT_NAME = "$(TARGET_NAME)";
				SUPPORTED_PLATFORMS = iphonesimulator;
				SWIFT_APPROACHABLE_CONCURRENCY = YES;
				SWIFT_UPCOMING_FEATURE_MEMBER_IMPORT_VISIBILITY = YES;
				SWIFT_VERSION = 5.0;
				TARGETED_DEVICE_FAMILY = "1,2";
				TEST_TARGET_NAME = AndariumPreview;
			};
			name = Debug;
		};
		F20000000000000000000015 /* Release */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				CODE_SIGN_STYLE = Automatic;
				CURRENT_PROJECT_VERSION = 1;
				GENERATE_INFOPLIST_FILE = YES;
				MARKETING_VERSION = 1.2;
				PRODUCT_BUNDLE_IDENTIFIER = com.imxieyi.AndariumPreviewUITests;
				PRODUCT_NAME = "$(TARGET_NAME)";
				SUPPORTED_PLATFORMS = iphonesimulator;
				SWIFT_APPROACHABLE_CONCURRENCY = YES;
				SWIFT_UPCOMING_FEATURE_MEMBER_IMPORT_VISIBILITY = YES;
				SWIFT_VERSION = 5.0;
				TARGETED_DEVICE_FAMILY = "1,2";
				TEST_TARGET_NAME = AndariumPreview;
			};
			name = Release;
		};
/* End XCBuildConfiguration section */

/* Begin XCConfigurationList section */
		8AF5E8CA302C966200B19616 /* Build configuration list for PBXProject "Andarium" */ = {
			isa = XCConfigurationList;
			buildConfigurations = (
				8AF5E8F0302C966400B19616 /* Debug */,
				8AF5E8F1302C966400B19616 /* Release */,
			);
			defaultConfigurationIsVisible = 0;
			defaultConfigurationName = Release;
		};
		F20000000000000000000001 /* Build configuration list for PBXNativeTarget "Andarium" */ = {
			isa = XCConfigurationList;
			buildConfigurations = (
				F20000000000000000000002 /* Debug */,
				F20000000000000000000003 /* Release */,
			);
			defaultConfigurationIsVisible = 0;
			defaultConfigurationName = Release;
		};
		F20000000000000000000004 /* Build configuration list for PBXNativeTarget "AndariumTests" */ = {
			isa = XCConfigurationList;
			buildConfigurations = (
				F20000000000000000000005 /* Debug */,
				F20000000000000000000006 /* Release */,
			);
			defaultConfigurationIsVisible = 0;
			defaultConfigurationName = Release;
		};
		F20000000000000000000007 /* Build configuration list for PBXNativeTarget "AndariumUITests" */ = {
			isa = XCConfigurationList;
			buildConfigurations = (
				F20000000000000000000008 /* Debug */,
				F20000000000000000000009 /* Release */,
			);
			defaultConfigurationIsVisible = 0;
			defaultConfigurationName = Release;
		};
		F20000000000000000000010 /* Build configuration list for PBXNativeTarget "AndariumPreview" */ = {
			isa = XCConfigurationList;
			buildConfigurations = (
				F20000000000000000000011 /* Debug */,
				F20000000000000000000012 /* Release */,
			);
			defaultConfigurationIsVisible = 0;
			defaultConfigurationName = Release;
		};
		F20000000000000000000013 /* Build configuration list for PBXNativeTarget "AndariumPreviewUITests" */ = {
			isa = XCConfigurationList;
			buildConfigurations = (
				F20000000000000000000014 /* Debug */,
				F20000000000000000000015 /* Release */,
			);
			defaultConfigurationIsVisible = 0;
			defaultConfigurationName = Release;
		};
/* End XCConfigurationList section */

/* Begin XCLocalSwiftPackageReference section */
		B20000000000000000000002 /* XCLocalSwiftPackageReference "AndariumCore" */ = {
			isa = XCLocalSwiftPackageReference;
			relativePath = AndariumCore;
		};
		B20000000000000000000012 /* XCLocalSwiftPackageReference "../GuestHost/Core" */ = {
			isa = XCLocalSwiftPackageReference;
			relativePath = ../GuestHost/Core;
		};
/* End XCLocalSwiftPackageReference section */

/* Begin XCSwiftPackageProductDependency section */
		B20000000000000000000003 /* AndariumCore */ = {
			isa = XCSwiftPackageProductDependency;
			package = B20000000000000000000002 /* XCLocalSwiftPackageReference "AndariumCore" */;
			productName = AndariumCore;
		};
		B20000000000000000000013 /* GuestHostCore */ = {
			isa = XCSwiftPackageProductDependency;
			package = B20000000000000000000012 /* XCLocalSwiftPackageReference "../GuestHost/Core" */;
			productName = GuestHostCore;
		};
/* End XCSwiftPackageProductDependency section */
	};
	rootObject = 8AF5E8C7302C966200B19616 /* Project object */;
}
"""

WORKSPACE_DATA = """<?xml version="1.0" encoding="UTF-8"?>
<Workspace
   version = "1.0">
   <FileRef
      location = "self:">
   </FileRef>
</Workspace>
"""

def main():
    repo_root = Path(__file__).resolve().parents[1]
    proj_dir = repo_root / "Andarium" / "Andarium.xcodeproj"
    pbxproj_path = proj_dir / "project.pbxproj"
    workspace_dir = proj_dir / "project.xcworkspace"
    workspace_data_path = workspace_dir / "contents.xcworkspacedata"

    workspace_dir.mkdir(parents=True, exist_ok=True)
    with open(workspace_data_path, "w", encoding="utf-8") as f:
        f.write(WORKSPACE_DATA)
    print(f"Wrote {workspace_data_path}")

    with open(pbxproj_path, "w", encoding="utf-8") as f:
        f.write(PBXPROJ_CONTENT)
    print(f"Wrote {pbxproj_path}")

if __name__ == "__main__":
    main()
