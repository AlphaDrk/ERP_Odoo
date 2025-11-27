{
    "name": "Library Management",
    "summary": "Manage library catalog and book lending.",
    "description": """
Library Management System
========================

- Manage books, authors, and categories.
- Track lending and returns.
- Include demo data for testing.
""",
    "author": "Nassim Fr",
    "license": "AGPL-3",
    "website": "https://github.com/PacktPublishing/Odoo-18-Development-Essentials",
    "version": "18.0.1.0.0",
    "depends": ["base"],
    "category": "Services/Library",
    "data": [
        "security/library_security.xml",
        "security/ir.model.access.csv",
        "views/book_view.xml",
        "views/category_view.xml",
        "views/library_menu.xml",
        "views/book_list_template.xml",
        "demo/demo.xml",
    ],
    "demo": [
        "data/res.partner.csv",
        "data/library.book.csv",
        "data/book_demo.xml",
    ],
    "application": True,
    "installable": True,
    "auto_install": False,
}
