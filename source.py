import decman
from modules.system import SystemModule
from modules.desktop import DesktopModule 
from modules.applications import ApplicationsModule
from modules.development import DevelopmentModule


decman.modules += [
    SystemModule(),
    DesktopModule(),
    ApplicationsModule(),
    DevelopmentModule(),
]
