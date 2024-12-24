ADMIN_CONFIG = (

    {
        'app': 'ourassociations', "label": "Nuestra Asociación",
        'models': [
            {
                'model': 'ourassociations.OurAssociations',
                'label': u'Conoce ASBANC',
            },

            {
                'model': 'ourassociations.UnionActivities',
                'label': u'Actividad Gremial',
            },
            {
                'model': 'ourassociations.Regulations',
                'label': u'Regulaciones',
            },

        ],
    },
    {
        'app': 'banked_customers', "label": "Clientes Bancarizados",
        'models': [
            {
                'model': 'banked_customers.ThemesBanked',
                'label': u'Temas',
            },
            {
                'model': 'banked_customers.TipsBanked',
                'label': u'Consejos',
            },
        ],
    },

    {
        'app': 'no_banked_customers', "label": "Clientes No Bancarizados",
        'models': [
            {
                'model': 'no_banked_customers.ThemesNoBanked',
                'label': u'Temas',
            },
            {
                'model': 'no_banked_customers.TipsNoBanked',
                'label': u'Consejos',
            },
        ],
    },
    {
        'app': 'service', "label": "Servicios",
        'models': [
            {
                'model': 'service.Types',
                'label': u'Tipo',
            },
            {
                'model': 'service.Services',
                'label': u'Servicios',
            },
            {
                'model': 'service.Contacts',
                'label': u'Solicitudes de Contacto',
            },

        ],
    },
    {
        'app': 'stadisticts', "label": "Estadisticas Del Sector",
        'models': [
            {
                'model': 'stadisticts.Rates',
                'label': u'Tasa limabor',
            },
            {
                'model': 'stadisticts.TrimesterReports',
                'label': u'Informe trimestral',
            }, {
                'model': 'stadisticts.BankingReports',
                'label': u'Informe Bancario',
            },
        ],
    },
    {
        'app': 'mediacontents', "label": "Eventos y Noticias",
        'models': [
            {
                'model': 'mediacontents.Theme',
                'label': u'Temas',
            },
            {
                'model': 'mediacontents.EventWebinar',
                'label': u'Página Eventos y Webinars',
            },
            {
                'model': 'mediacontents.Webinar',
                'label': u'Webinars',
            },
            {
                'model': 'mediacontents.MediaContent',
                'label': u'Sala de Prensa',
            },
            {
                'model': 'mediacontents.New',
                'label': u'Noticias',
            },
            {
                'model': 'mediacontents.Event',
                'label': u'Eventos',
            },
            {
                'model': 'mediacontents.EventRegister',
                'label': u'Inscripción en Evento',
            },
        ],
    },

    {
        'app': 'cms', "label": "CMS",
        'models': [
            {
                'model': 'cms.Home',
                'label': u'Home',
            },
            {
                'model': 'cms.Contact',
                'label': u'Solicitud de Contacto',
            },
            {
                'model': 'cms.OtherPages',
                'label': u'Otras Paginas',
            },
            {
                'model': 'cms.Glossary',
                'label': u'Glosario',
            },
            {
                'model': 'cms.Faq',
                'label': u'Preguntas Frecuentes',
            },
            {
                'model': 'cms.PrivatePolicy',
                'label': u'Politicas de Privacidad',
            },
            {
                'model': 'cms.TermConditions',
                'label': u'Terminos & Condiciones',
            },
            {
                'model': 'cms.RateSimulations',
                'label': u'Simuladores de Tasas y Gastos',
            },
            {
                'model': 'cms.HeaderFooter',
                'label': u'Header & Footer',
            },
            {
                'model': 'cms.SocialNetworkIcons',
                'label': u'Íconos Redes Sociales',
            },
        ]
    },
    {
        'app': 'extra', "label": "Extras",
        'models': [
            {
                'model': 'extra.Email',
                'label': u'Correos',
            },
            {
                'model': 'extra.ComplaintBook',
                'label': u'Libro de Reclamaciones',
            },
            {
                'model': 'extra.SEO',
                'label': u'SEO'
            },
            {
                'model': 'extra.Gallery',
                'label': u'Galería'
            }

        ],
    },
    {
        'app': 'auth', "label": "Configuraciones",
        'models': [
            {
                'model': 'auth.Group',
                'label': u'Perfiles',
            },
            {
                'model': 'users.User',
                'label': u'Usuarios',
            },

        ],
    },
    {
        'app': 'useraudit', "label": "Auditoría Usuarios",
        'models': [
            {
                'model': 'useraudit.LoginLog',
                'label': u'Inicio Sesión',
            },
            {
                'model': 'useraudit.FailedLoginLog',
                'label': u'Intento Fallidos',
            },
            {
                'model': 'useraudit.LoginAttempt',
                'label': u'Intento Inicio Sesión',
            },
        ],
    },

    {
        'app': 'admin', "label": "Auditoría Contenido",
        'models': [
            {
                'model': 'admin.LogEntry',
                'label': u'Entrada de Registro',
            },

        ],
    },

    {
        'app': 'errorlog', "label": "Auditoría Errores",
        'models': [
            {
                'model': 'errorlog.Error',
                'label': u'Entrada de Excepciones',
            },

        ],
    },

    {
        'app': 'foro', "label": "Foro (Blogs)", 
        'models': [
            {
                'model': 'foro.PostCategory',
                'label': u'Post Categorías',
            },
            {
                'model': 'foro.Post',
                'label': u'Foro Post',
            },
            {
                'model': 'foro.Comment',
                'label': u'Foro Comentarios',
            },
        ],
    },

    {
        'app': 'zoila', "label": "Zoyla",
        'models': [
            {
                'model': 'zoila.Article',
                'label': u'Árticulo',
            },

        ],
    },
)
