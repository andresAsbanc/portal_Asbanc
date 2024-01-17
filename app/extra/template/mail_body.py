from django.conf import settings
from app.cms.models import SocialNetwork


def ComplaintBookBodyEmail(username='', type_event='', identifier='', register_date='', service='', detail='',
                           email_user=''):
    username = username,
    type_event = type_event,
    identifier = identifier,
    register_date = register_date,
    service = service,
    detail = detail,
    email_user = email_user,
    facebook_image = f'{settings.BASE_URL_FRONTEND}/static/images/email/facebook-circular-logo.png',
    instagram_image = f'{settings.BASE_URL_FRONTEND}/static/images/email/instagram-logo.png',
    twitter_image = f'{settings.BASE_URL_FRONTEND}/static/images/email/twitter.png',
    linkedin_image = f'{settings.BASE_URL_FRONTEND}/static/images/email/linkedin.png',
    youtube_image = f'{settings.BASE_URL_FRONTEND}/static/images/email/youtube.png',
    logo_image = f'{settings.BASE_URL_FRONTEND}/static/images/email/logo.png',
    more_image = f'{settings.BASE_URL_FRONTEND}/static/images/email/mas.png',
    social_network = SocialNetwork.objects
    facebook = '' if not social_network.filter(option=SocialNetwork.FB).exists() else social_network.filter(
        option=SocialNetwork.FB).last().link,
    twitter = '' if not social_network.filter(option=SocialNetwork.TW).exists() else social_network.filter(
        option=SocialNetwork.TW).last().link,
    linkedin = '' if not social_network.filter(option=SocialNetwork.LK).exists() else social_network.filter(
        option=SocialNetwork.LK).last().link,
    youtube = '' if not social_network.filter(option=SocialNetwork.YT).exists() else social_network.filter(
        option=SocialNetwork.YT).last().link,
    instagram = '' if not social_network.filter(option=SocialNetwork.IG).exists() else social_network.filter(
        option=SocialNetwork.IG).last().link,

    return '<html>' \
           '<head>' \
           '<meta name="viewport" content="width=device-width">' \
           '<meta http-equiv="Content-Type" content="text/html; charset=utf-8">' \
           '<title>Asbacn</title>' \
           '<style type="text/css">' \
           ' #outlook a {' \
           '    padding: 0;' \
           '  }' \
           ' body {' \
           ' width: 100% !important;' \
           '  min-width: 100%;' \
           '  -webkit-text-size-adjust: 100%;' \
           '  -ms-text-size-adjust: 100%;' \
           '  margin: 0 auto;' \
           '  padding: 0;' \
           ' background-color: #ffffff;' \
           ' -webkit-font-smoothing: antialiased;' \
           '}' \
           'table {' \
           ' border-collapse: collapse;' \
           '  mso-table-lspace: 0pt;' \
           '  mso-table-rspace: 0pt;' \
           ' }' \
           'table.pagebody {' \
           ' height: auto;' \
           ' width: 100%;' \
           ' }' \
           'table[class="liquid"],' \
           'td[class="liquid"] {' \
           '  width: 100% !important;' \
           ' clear: both !important;' \
           ' min-width: 100% !important;' \
           '}' \
           'table.container table.row {' \
           'display: block;' \
           '}' \
           'td.wrapper {' \
           ' padding: 10px 0px 0px 0px;' \
           ' position: relative;' \
           '}' \
           'table.columns {' \
           ' margin: 0 auto;' \
           '}' \
           ' table.docerow {' \
           ' width: 600px;' \
           '}' \
           '.panel {' \
           ' background: #f2f2f2 !important;' \
           ' border: 1px solid #d9d9d9 !important;' \
           ' padding: 10px !important;' \
           '}' \
           'div,' \
           'p,' \
           'a,' \
           ' i,' \
           'td {' \
           ' -webkit-text-size-adjust: none;' \
           ' margin: 0;' \
           ' padding: 0;' \
           '}' \
           '.img-inline {' \
           ' display: inline-block !important;' \
           ' float: none !important;' \
           '}' \
           '.ExternalClass table[class="ecxpagebody"] .ecxcontainer {' \
           'width: 600px !important;' \
           '}' \
           '.ExternalClass table.ecxfixie9 {' \
           ' width: 600px !important;' \
           ' height: auto;' \
           ' margin: 0 auto !important;' \
           ' margin: 0 auto !important;' \
           '}' \
           '@media screen and (max-width: 480px) {' \
           'table.fullwidth {' \
           '   width: 100% !important;' \
           ' float: none !important;' \
           ' table-layout: fixed;' \
           '}' \
           'td.spacercinco {' \
           ' width: 5% !important;' \
           '}' \
           'table.fullwidth .tablas-responsive {' \
           ' width: 80% !important;' \
           '}' \
           'table.fullwidth .tablas-responsive table,' \
           'table.fullwidth .tablas-responsive table td {' \
           'width: 75% !important;' \
           '}' \
           'table.fullwidth .tablas-responsive table td .img-responsive {' \
           'width: 100% !important;' \
           '}' \
           'table.fullwidth .tablas-responsive table td .btn-responsive {' \
           'width: 60% !important;' \
           '}' \
           'table.fullwidth .tablas-responsive table td p.letter {' \
           'font-size: 1.2em;' \
           'line-height: 20px;' \
           '}' \
           'table.columns .containermid td p.letter-letter-big {' \
           ' font-size: 16px;' \
           ' line-height: 22px;' \
           '}' \
           ' table.columns .containermid td p.letter-small {' \
           ' font-size: 14px;' \
           ' line-height: 20px;' \
           '}' \
           '}' \
           '</style>' \
           '</head>' \
           '<body>' \
           '<table class="pagebody" width="100%">' \
           '<tr>' \
           '<td class="centermobile fixie9" align="center" valign="top" width="100%" style="margin: 0 auto !important;">' \
           '<center>' \
           '<table class="container" width="600" border="0" cellspacing="0" cellpadding="0" style="margin: 0 auto !important;">' \
           ' <!-- Begin Banner -->' \
           '<tr bgcolor="#001D85">' \
           '<td align="center" valign="top">' \
           '<table class="row" width="600" border="0" cellspacing="0" cellpadding="0" bgcolor="#001D85">' \
           '<tr>' \
           '<td height="10"></td>' \
           '</tr>' \
           '<tr >' \
           '<td style="padding:10px">' \
           f'<p style="color:white;font-family: Arial, Helvetica, sans-serif;padding-left:20px">Hola, <span style="color:#4FC5E9">{username[0]}</span></p>' \
           '</td>' \
           '<td style="width:250px"></td>' \
           '<td>' \
           f'<img src="{logo_image[0]}" alt="">' \
           '</td>' \
           '</tr>' \
           '</table>' \
           '</td>' \
           '</tr>' \
           '<tr bgcolor="#001D85" align="center">' \
           f'<td><img style="padding-top:40px;padding-bottom:10px;" src="{more_image[0]}" alt=""></td>' \
           '</tr>' \
           '<tr bgcolor="#001D85" align="center">' \
           f'<td style="color:white;font-size:30px;font-family: Arial, Helvetica, sans-serif;padding-bottom:30px">Hemos recibido tu <br>{type_event[0]}</td>' \
           '</tr>' \
           '<!-- End Banner -->' \
           '<!-- Begin body -->' \
           '<tr>' \
           '<td align="center" valign="top">' \
           '<table width="500" class="fullwidth" align="center" border="0" cellspacing="0" cellpadding="0">' \
           '<tr>' \
           '<td height="25"></td>' \
           '</tr>' \
           '<tr>' \
           '<td width="500" class="fullwidth" align="left" valign="top" >' \
           '<table width="500" class="fullwidth" align="center" border="0" cellspacing="0" cellpadding="0">' \
           '<tr>' \
           f'<td align="center" valign="top" style="font-family: Arial, Helvetica, sans-serif; font-size: 15px; color: #696969; padding-bottom: 25px;"><b style="color:#696969">Reclamo: # <span style="color:#F142AF">{identifier[0]}</span></b><br> del {register_date[0]}</td>' \
           '</tr>' \
           '</table>' \
           '<table width="500" class="fullwidth" align="center" border="0" cellspacing="0" cellpadding="0">' \
           '<tr>' \
           '</tr>' \
           '<tr>' \
           f'<td align="center" valign="top" style="font-family: Arial, Helvetica, sans-serif; font-size: 15px; color: #696969; line-height: 20px;"><span style="font-weight: bold; font-size: 15px; color: #696969;">Servicio: {service[0]}</span></td>' \
           '</tr>' \
           '<tr>' \
           '<td height="30"></td>' \
           '</tr>' \
           '<tr>' \
           f'<td style="font-family: Arial, Helvetica, sans-serif; font-size: 15px; color: #696969; line-height: 20px;">{detail[0]}' \
           '</tr>' \
           '<tr>' \
           '<td height="20"></td>' \
           '</tr>' \
           '<tr>' \
           '<td style="font-family: Arial, Helvetica, sans-serif; font-size: 15px; color: #696969; line-height: 20px;">' \
           f'Te responderemos vía: {email_user[0]}' \
           '</td>' \
           '</tr>' \
           '</table>' \
           '</td>' \
           '</tr>' \
           '<tr>' \
           '<td height="30"></td>' \
           '</tr>' \
           '</table>' \
           '</td>' \
           '</tr>' \
           '<!-- End Body -->' \
           '<!-- Begin Footer -->' \
           '<tr>' \
           '<td>' \
           '<table width="100%" class="row" border="0" cellspacing="0" cellpadding="0" bgcolor="#021987">' \
           '<tr>' \
           '<td height="30"></td>' \
           '</tr>' \
           '<tr>' \
           '<td align="center" width="600">' \
           '<table width="490" border="0" cellspacing="0" cellpadding="0">' \
           '<tr>' \
           '<td align="center">' \
           f'<a style="margin-left:5px;margin-right:5px" href="{facebook[0]}"><img src="{facebook_image[0]}" alt=""></a>' \
           f'<a style="margin-left:5px;margin-right:5px" href="{instagram[0]}"><img src="{instagram_image[0]}" alt=""></a>' \
           f'<a style="margin-left:5px;margin-right:5px" href="{linkedin[0]}"><img src="{linkedin_image[0]}" alt=""></a>' \
           f'<a style="margin-left:5px;margin-right:5px" href="{twitter[0]}"><img src="{twitter_image[0]}" alt=""></a>' \
           f'<a style="margin-left:5px;margin-right:5px" href="{youtube[0]}"><img src="{youtube_image[0]}" alt=""></a>' \
           '</td>' \
           '</tr>' \
           '<tr>' \
           '<td height="15"></td>' \
           '</tr>' \
           '<tr>' \
           '<td style="color:#4FC5E9;font-family: Arial, Helvetica, sans-serif;"  align="center">©ASBANC. Todos los derechos reservados 2020</td>' \
           '</tr>' \
           '<tr>' \
           '<td height="25"></td>' \
           '</tr>' \
           '</table>' \
           '</td>' \
           '</tr>' \
           '</table>' \
           '</td>' \
           '</tr>' \
           '<!-- End Footer -->' \
           '</table>' \
           '</center>' \
           '</td>' \
           '</tr>' \
           '</table>' \
           '</body>' \
           '</html>'
