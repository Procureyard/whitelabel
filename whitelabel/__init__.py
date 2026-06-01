# -*- coding: utf-8 -*-
from __future__ import unicode_literals

__version__ = '0.0.1'
__logo__ = "/assets/whitelabel/images/whitelabel_logo.jpg"

try:
	import frappe
except ModuleNotFoundError:
	frappe = None

if frappe and getattr(frappe, "conf", None):
	app_logo_url = frappe.conf.get("app_logo_url")
	if app_logo_url:
		__logo__ = app_logo_url
