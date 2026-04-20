{
    'name': 'Smart Purchase System',
    'version': '1.0',
    'depends': ['purchase', 'stock', 'account'],
    'data': [
        'security/ir.model.access.csv',
        'views/purchase_views.xml',
        'wizard/confirm_wizard_view.xml',
    ],
    'installable': True,
}