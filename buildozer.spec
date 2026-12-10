[app]
title = Cleaner
package.name = cleaner
package.domain = org.test
source.dir = .
source.include_exts = py
version = 0.1
requirements = python3,kivy,pyjnius
orientation = portrait
android.permissions = PACKAGE_USAGE_STATS,KILL_BACKGROUND_PROCESSES,FOREGROUND_SERVICE,POST_NOTIFICATIONS
services = cleaner:service.py:foreground
android.api = 33
android.minapi = 24
android.archs = arm64-v8a
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
