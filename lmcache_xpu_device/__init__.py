# SPDX-License-Identifier: Apache-2.0
"""External LMCache XPU device plugin."""

# First Party
from lmcache_xpu_device.device import XpuDeviceSpec
from lmcache_xpu_device.device_ops import XpuDeviceOps

__all__ = ["XpuDeviceOps", "XpuDeviceSpec"]
