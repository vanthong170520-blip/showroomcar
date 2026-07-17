import flet as ft
import inspect
print('Dropdown __init__ signature:', inspect.signature(ft.Dropdown.__init__))
print('Dropdown attrs:', [a for a in dir(ft.Dropdown) if not a.startswith('_')])
print('Dropdown annotations:', getattr(ft.Dropdown.__init__, '__annotations__', {}))
