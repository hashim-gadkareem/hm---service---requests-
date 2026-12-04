# Copyright (c) 2026, Hashim Gadkareem and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import today


class ServiceRequest(Document):
	def on_update(self):
		"""Keep completed_date in sync with the workflow state.

		Stamps today's date the moment the request reaches the
		"Completed" workflow state, and clears it again if the
		request ever leaves that state.
		"""
		if self.workflow_state == "Completed":
			if not self.completed_date:
				self.db_set("completed_date", today(), update_modified=False)
		elif self.completed_date:
			self.db_set("completed_date", None, update_modified=False)
