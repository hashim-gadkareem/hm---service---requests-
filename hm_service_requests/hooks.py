app_name = "hm_service_requests"
app_title = "HM Service Requests"
app_publisher = "Hashim Gadkareem"
app_description = "Service and maintenance request management with workflow tracking, service visits, reporting and work-order printing."
app_email = "hisho912@gmail.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "hm_service_requests",
# 		"logo": "/assets/hm_service_requests/logo.png",
# 		"title": "HM Service Requests",
# 		"route": "/hm_service_requests",
# 		"has_permission": "hm_service_requests.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/hm_service_requests/css/hm_service_requests.css"
# app_include_js = "/assets/hm_service_requests/js/hm_service_requests.js"

# include js, css files in header of web template
# web_include_css = "/assets/hm_service_requests/css/hm_service_requests.css"
# web_include_js = "/assets/hm_service_requests/js/hm_service_requests.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "hm_service_requests/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "hm_service_requests/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "hm_service_requests.utils.jinja_methods",
# 	"filters": "hm_service_requests.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "hm_service_requests.install.before_install"
after_install = "hm_service_requests.setup.after_install"

# Uninstallation
# ------------

# before_uninstall = "hm_service_requests.uninstall.before_uninstall"
# after_uninstall = "hm_service_requests.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "hm_service_requests.utils.before_app_install"
# after_app_install = "hm_service_requests.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "hm_service_requests.utils.before_app_uninstall"
# after_app_uninstall = "hm_service_requests.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "hm_service_requests.build.after_build"

# To hook into the build process of other apps
# The list of apps being built is passed as an argument

# after_app_build = "hm_service_requests.build.after_app_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "hm_service_requests.notifications.get_notification_config"

# Awesome Bar
# -----------
# Extra search results: list of dicts with label, description, route, index.
# route: ["List", "ToDo"], "/desk/docs/some/page", or "https://example.com"
# awesomebar_search = ["hm_service_requests.search.awesomebar_results"]

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"hm_service_requests.tasks.all"
# 	],
# 	"daily": [
# 		"hm_service_requests.tasks.daily"
# 	],
# 	"hourly": [
# 		"hm_service_requests.tasks.hourly"
# 	],
# 	"weekly": [
# 		"hm_service_requests.tasks.weekly"
# 	],
# 	"monthly": [
# 		"hm_service_requests.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "hm_service_requests.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "hm_service_requests.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "hm_service_requests.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["hm_service_requests.utils.before_request"]
# after_request = ["hm_service_requests.utils.after_request"]

# Job Events
# ----------
# before_job = ["hm_service_requests.utils.before_job"]
# after_job = ["hm_service_requests.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"hm_service_requests.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

