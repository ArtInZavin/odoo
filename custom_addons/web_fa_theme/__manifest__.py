# -*- coding: utf-8 -*-
{
    'name': 'Web Fa Theme',
    'version': "19.0.1.0.0",
    'summary': 'Brief description of the module',
    'description': '''
        Detailed description of the module
    ''',
    'category': 'Uncategorized',
    'author': '',
    'company': '',
    'maintainer': '',
    'website': '',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/web_fa_theme_views.xml',
    ],
    'license': 'LGPL-3',
    'installable': True,
    'application': False,
    'auto_install': False,
    'assets': {
        'web.assets_backend': [
            'web_fa_theme/static/src/scss/fonts.scss',
        ],
    },
}
