# Copyright (c) 2026, Hashim Gadkareem and contributors
# For license information, please see license.txt

import frappe

WORKFLOW_STATES = [
	("New", "Primary"),
	("Assigned", "Info"),
	("In Progress", "Warning"),
	("Completed", "Success"),
	("Closed", "Inverse"),
]

WORKFLOW_ACTIONS = ["Assign", "Start Work", "Complete", "Close"]

TRANSITIONS = [
	("New", "Assign", "Assigned"),
	("Assigned", "Start Work", "In Progress"),
	("In Progress", "Complete", "Completed"),
	("Completed", "Close", "Closed"),
]


def after_install():
	create_workflow_states()
	create_workflow_action_masters()
	create_service_request_workflow()
	frappe.db.commit()


def create_workflow_states():
	for state_name, style in WORKFLOW_STATES:
		if not frappe.db.exists("Workflow State", state_name):
			frappe.get_doc(
				{
					"doctype": "Workflow State",
					"workflow_state_name": state_name,
					"style": style,
				}
			).insert(ignore_permissions=True)


def create_workflow_action_masters():
	for action_name in WORKFLOW_ACTIONS:
		if not frappe.db.exists("Workflow Action Master", action_name):
			frappe.get_doc(
				{
					"doctype": "Workflow Action Master",
					"workflow_action_name": action_name,
				}
			).insert(ignore_permissions=True)


def create_service_request_workflow():
	if frappe.db.exists("Workflow", "Service Request Workflow"):
		return

	workflow = frappe.get_doc(
		{
			"doctype": "Workflow",
			"workflow_name": "Service Request Workflow",
			"document_type": "Service Request",
			"is_active": 1,
			"override_status": 0,
			"send_email_alert": 0,
			"workflow_state_field": "workflow_state",
			"states": [
				{
					"state": state_name,
					"doc_status": "0",
					"allow_edit": "System Manager",
					"update_field": "workflow_state",
					"update_value": state_name,
				}
				for state_name, _style in WORKFLOW_STATES
			],
			"transitions": [
				{
					"state": from_state,
					"action": action,
					"next_state": to_state,
					"allowed": "System Manager",
					"allow_self_approval": 1,
				}
				for from_state, action, to_state in TRANSITIONS
			],
		}
	)
	workflow.insert(ignore_permissions=True)
