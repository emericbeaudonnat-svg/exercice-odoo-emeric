# -*- coding: utf-8 -*-

{
    'name': 'Carpooling application',
    'version': '1.0',
    'description': """
                    Module to help you to organize the traject with your employees.
                    Make your life easier !
                    """,
    'autor': 'Nalios',
    'website': 'www.nalios.be',   
    'license': 'LGPL-3',
    'category': 'Customizations',
    'depends': ['base','sale'],
    'data': ['security/ir.model.access.csv', # importation des droits
             'views/carpooling_views.xml',   # importation de la vue (record)
             'views/carpooling_menus.xml',],           
}