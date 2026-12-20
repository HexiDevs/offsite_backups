# Copyright (c) 2026, HexiDevs and contributors
# For license information, please see license.txt

import frappe


def has_app_permission() -> bool:
	"""Whether the current user may see Offsite Backups on the apps screen.

	The app is a set of backup destination settings, so it is offered to the people who
	configure backups: Administrator and System Managers.
	"""
	if frappe.session.user == "Administrator":
		return True

	return "System Manager" in frappe.get_roles()
