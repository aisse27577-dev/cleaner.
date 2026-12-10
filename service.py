import time
from jnius import autoclass

PythonService = autoclass('org.kivy.android.PythonService')
Context = autoclass('android.content.Context')
Event = autoclass('android.app.usage.UsageEvents$Event')

service = PythonService.mService
usm = service.getSystemService(Context.USAGE_STATS_SERVICE)
am = service.getSystemService(Context.ACTIVITY_SERVICE)

# Apps that must never be closed (edit this list)
WHITELIST = {
    service.getPackageName(),
    'com.android.systemui',
    'com.android.launcher3',
    'com.google.android.inputmethod.latin',
}


def foreground_app():
    end = int(time.time() * 1000)
    events = usm.queryEvents(end - 5000, end)
    e, last = Event(), None
    while events.hasNextEvent():
        events.getNextEvent(e)
        if e.getEventType() == 1:  # MOVE_TO_FOREGROUND
            last = e.getPackageName()
    return last


prev = None
while True:
    try:
        cur = foreground_app()
        if cur and cur != prev:
            if prev and prev not in WHITELIST:
                am.killBackgroundProcesses(prev)
            prev = cur
    except Exception:
        pass
    time.sleep(1)
