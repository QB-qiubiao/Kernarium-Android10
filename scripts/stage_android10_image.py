#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""
Stage Android 10 (phhusson v222 vanilla GSI) for Andarium on iOS.
Generates release-manifest.json, guest/partition-layout.json, and boot/kernel-command-line.txt.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUTPUT = ROOT / ".build/andarium-system"

KERNEL_CMDLINE = (
    "init=/init console=ttyS0 androidboot.hardware=cutf_cvm "
    "androidboot.fstab_suffix=uml androidboot.boot_devices=uml-blkdev.0,uml-blkdev.1 "
    "androidboot.selinux=permissive androidboot.serialconsole=1 androidboot.console=hvc0 "
    "androidboot.hypervisor.vm.supported=0 androidboot.hypervisor.protected_vm.supported=0 "
    "androidboot.setupwizard_mode=DISABLED androidboot.enable_bootanimation=0 "
    "androidboot.serialno=G74C7XL766 androidboot.verifiedbootstate=orange "
    "androidboot.vbmeta.device_state=unlocked androidboot.flash.locked=0 "
    "printk.devkmsg=on audit=0 panic=-1 rcupdate.rcu_expedited=1 "
    "8250.nr_uarts=4 loop.max_part=7 nbd.nbds_max=0"
)

def sha256_file(path: Path) -> str:
    hasher = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(1024 * 1024):
            hasher.update(chunk)
    return hasher.hexdigest()

def stage_android10(system_img_path: Path, output_dir: Path) -> None:
    if not system_img_path.is_file():
        raise FileNotFoundError(f"System image not found at {system_img_path}")

    print(f"[*] Reading and hashing system image: {system_img_path}")
    file_size = system_img_path.stat().st_size
    img_sha256 = sha256_file(system_img_path)
    print(f"[*] Size: {file_size} bytes ({file_size / (1024*1024):.2f} MB)")
    print(f"[*] SHA-256: {img_sha256}")

    # Prepare directories
    guest_dir = output_dir / "guest"
    boot_dir = output_dir / "boot"
    guest_dir.mkdir(parents=True, exist_ok=True)
    boot_dir.mkdir(parents=True, exist_ok=True)

    dest_system_img = guest_dir / "system.img"
    if dest_system_img.resolve() != system_img_path.resolve():
        print(f"[*] Copying system.img to {dest_system_img}...")
        shutil.copyfile(system_img_path, dest_system_img)

    # 1. Write boot/kernel-command-line.txt
    cmdline_file = boot_dir / "kernel-command-line.txt"
    cmdline_file.write_text(KERNEL_CMDLINE.strip() + "\n", encoding="utf-8")
    print(f"[+] Wrote {cmdline_file}")

    # 2. Write guest/partition-layout.json
    partition_layout = {
        "schema_version": 2,
        "system_disk": {
            "size_bytes": file_size,
            "sectors": file_size // 512,
            "sector_size": 512,
            "sha256": img_sha256,
            "partitions": [
                {
                    "name": "system",
                    "role": "system",
                    "start_sector": 0,
                    "sector_count": file_size // 512,
                    "type": "linux-filesystem"
                }
            ]
        },
        "data_disk": {
            "minimum_size_bytes": 1073741824,
            "default_size_bytes": 4294967296,
            "maximum_size_bytes": 34359738368,
            "sector_size": 512
        }
    }
    layout_file = guest_dir / "partition-layout.json"
    layout_file.write_text(json.dumps(partition_layout, indent=2), encoding="utf-8")
    print(f"[+] Wrote {layout_file}")

    # 3. Write release-manifest.json
    release_manifest = {
        "schema_version": 8,
        "release_id": "android10-quack-arm64-v222",
        "directory_name": "andarium-system",
        "product_family": "android10-quack-arm64",
        "android_major": 10,
        "build_fingerprint": "Apple/iPhone18_3/iPhone18_3:10/QP1A.191005.007.A3/v222:user/release-keys",
        "build_number": 2026120601,
        "security_patch": "2020-08-05",
        "system_disk": {
            "path": "guest/system.img",
            "size_bytes": file_size,
            "sha256": img_sha256
        },
        "partition_layout": {
            "path": "guest/partition-layout.json"
        },
        "kernel_command_line": {
            "path": "boot/kernel-command-line.txt"
        },
        "device": {
            "manufacturer": "Apple",
            "model": "iPhone18,3",
            "board": "t8150",
            "hardware": "V57AP",
            "serial": "G74C7XL766"
        }
    }
    manifest_file = output_dir / "release-manifest.json"
    manifest_file.write_text(json.dumps(release_manifest, indent=2), encoding="utf-8")
    print(f"[+] Wrote {manifest_file}")

    print("[SUCCESS] Android 10 staging completed successfully.")

def main() -> None:
    parser = argparse.ArgumentParser(description="Stage Android 10 system image for Andarium.")
    parser.add_argument("--system-img", type=Path, required=True, help="Path to raw Android 10 system.img")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="Output staging directory (.build/andarium-system)")
    args = parser.parse_args()

    stage_android10(args.system_img, args.output)

if __name__ == "__main__":
    main()
