import flet as ft
print('FontWeight attrs:', [a for a in dir(ft.FontWeight) if not a.startswith('_')])
print('Border attrs:', [a for a in dir(ft.Border) if not a.startswith('_')])
print('Has ft.border?', hasattr(ft, 'border'))
if hasattr(ft, 'border'):
	print('ft.border members sample:', [a for a in dir(ft.border) if not a.startswith('_')][:10])
print('Has EdgeInsets?', hasattr(ft, 'EdgeInsets'))
print('Dropdown __init__ annotations:', getattr(ft.Dropdown.__init__, '__annotations__', {}))
