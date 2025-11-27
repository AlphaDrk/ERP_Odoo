from odoo import http

class LibraryController(http.Controller):
    @http.route('/library_app', auth='public')
    def index(self, **kw):
        return "Library App is working!"
