from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from jnius import autoclass


def ask_permissions():
    try:
        from android.permissions import request_permissions, Permission
        request_permissions(["android.permission.POST_NOTIFICATIONS"])
    except Exception:
        pass


def open_usage_settings():
    from android import mActivity
    Intent = autoclass('android.content.Intent')
    Settings = autoclass('android.provider.Settings')
    mActivity.startActivity(Intent(Settings.ACTION_USAGE_ACCESS_SETTINGS))


def start_service():
    from android import mActivity
    Service = autoclass('org.test.cleaner.ServiceCleaner')
    Service.start(mActivity, '')


class CleanerApp(App):
    def build(self):
        ask_permissions()
        box = BoxLayout(orientation='vertical', padding=30, spacing=20)
        box.add_widget(Label(text='Cleaner'))
        b1 = Button(text='1) Grant Usage Access')
        b1.bind(on_release=lambda *a: open_usage_settings())
        b2 = Button(text='2) Start Service')
        b2.bind(on_release=lambda *a: start_service())
        box.add_widget(b1)
        box.add_widget(b2)
        return box


CleanerApp().run()
