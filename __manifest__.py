{
    'name': "Invoice",
    'summary': "Custom Tax Invoice Report matching exact design specifications",
    'description': """
        This module provides a custom tax invoice PDF report with the specific layout
        including Indian GST requirements, custom header, partner details,
        logistical fields, HSN details, and e-invoicing details.
    """,
    'author': "SUnil",
    'license': "LGPL-3",
    'version': '19.0.1.0.0',
    'depends': ['account', 'sale','project','sale_project', ],

    'data': [
        'security/security_access.xml',
        'views/report_actions.xml',
        'views/report_invoice.xml',
        'views/journal_menu.xml',
        # 'views/project_project.xml',
        'views/project_task.xml',
        'views/sale_order.xml',
        'views/mrp_production.xml',
    ],
    'installable': True,
    'application': True,
}
