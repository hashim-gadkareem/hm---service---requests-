// Copyright (c) 2026, Hashim Gadkareem and contributors
// For license information, please see license.txt

frappe.ui.form.on("Service Request", {
	onload(frm) {
		// Pre-fill the reported date for new requests.
		if (frm.is_new() && !frm.doc.reported_date) {
			frm.set_value("reported_date", frappe.datetime.get_today());
		}
	},

	refresh(frm) {
		if (frm.doc.priority === "Urgent") {
			frm.dashboard.set_headline_alert(
				__("This is an URGENT service request - please handle it immediately."),
				"red"
			);
		}
	},

	priority(frm) {
		if (frm.doc.priority === "Urgent") {
			frappe.msgprint({
				title: __("Urgent Priority"),
				message: __(
					"You set this request to Urgent priority. Make sure a technician is assigned right away."
				),
				indicator: "red",
			});
		}
	},
});
