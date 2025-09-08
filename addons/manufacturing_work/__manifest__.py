{
    'name': 'Manufacturing Work',
    'version': '1.0',
    'category': 'Manufacturing',
    'summary': 'Module to manage details and their statuses',
    'author': 'Vlad P',
    'depends': ['base'],
    'data': [
        # сначала создаём модель
        'views/detail_views.xml',
        # потом права доступа
        'security/ir.model.access.csv',
    ],
    'installable': True,
    'application': True,
}
