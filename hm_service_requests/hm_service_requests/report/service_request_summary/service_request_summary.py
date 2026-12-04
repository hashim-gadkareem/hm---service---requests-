# Copyright (c) 2026, Hashim Gadkareem and contributors
# For license information, please see license.txt

import frappe


def execute(filters=None):
	columns = [
		{
			"fieldname": "status",
			"label": "Status",
			"fieldtype": "Data",
			"width": 140,
		},
		{
			"fieldname": "request_type",
			"label": "Request Type",
			"fieldtype": "Data",
			"width": 140,
		},
		{
			"fieldname": "total_requests",
			"label": "Total Requests",
			"fieldtype": "Int",
			"width": 130,
		},
		{
			"fieldname": "urgent_requests",
			"label": "Urgent Requests",
			"fieldtype": "Int",
			"width": 130,
		},
	]

	data = frappe.db.sql(
		"""
		SELECT
			workflow_state AS status,
			request_type,
			COUNT(*) AS total_requests,
			SUM(CASE WHEN priority = 'Urgent' THEN 1 ELSE 0 END) AS urgent_requests
		FROM `tabService Request`
		GROUP BY workflow_state, request_type
		ORDER BY workflow_state, request_type
		""",
		as_dict=True,
	)

	return columns, data
