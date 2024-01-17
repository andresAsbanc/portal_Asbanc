<template>
    <b-modal id="modal-terminos" hide-header scrollable>
        <h6>Términos y Condiciones</h6>
        <p>
            <b>1. A través de Cookies</b><br/>
            ASBANC puede recolectar información a través de cookies de sesión. Una Cookie es un archivo pequeño que contiene datos que son creados y almacenados cuando visita un portal utilizando un computador o dispositivo móvil. Asimismo, una Cookie puede ser utilizada para hacer seguimiento a las actividades que el visitante realiza en el portal, a fin de facilitar su navegación a través del portal, distinguirle de otros usuarios, proporcionarle una mejor experiencia de navegación, e identificar problemas para nuestro portal.
            Las cookies de sesión almacenan información temporal y no son almacenados en su computador. Una vez que deja el portal, las cookies expiran y se inactivan.
            Las cookies de sesión son utilizadas en nuestro portal para determinar lo siguiente:
            <ul>
                <li>Qué páginas ha visitado y qué acciones ha tomado.</li>
                <li>Versión del navegador, hardware y sistema operativo.</li>
                <li>Dirección IP de su computador o dispositivo móvil</li>
                <li>Otra información de interés estadístico sobre el portal.</li>
            </ul>
        </p>
        <p>
            <b>2. A través del navegador</b><br/>
            Determinada información se recopila por la mayoría de navegadores o mediante dispositivos móviles, por ejemplo la dirección de Control de Acceso al Medio (MAC), el tipo de dispositivo, la resolución de la pantalla, la versión del sistema operativo y el tipo y versión de navegador. ASBANC puede utilizar esa información para garantizar que el portal funcione correctamente y por motivos de seguridad.
        </p>
        <p>
            <b>3. A través de la dirección IP</b><br/>
            Cada vez que un visitante accede al portal se identifica y se registra automáticamente en los archivos de nuestros servidores, la hora de la visita y las páginas visitadas. La recopilación de direcciones IP constituye una práctica estándar en Internet y muchos portales lo hacen en forma automática. Se utilizará la dirección IP para calcular los niveles de uso, cumplimiento,  seguridad y administración de nuestro portal.
        </p>
        <p>
            <b>4. A través de aplicaciones o Widgets de terceros</b><br/>
            Es posible que se permita al visitante compartir la información del portal en otra plataforma (por ejemplo, los botones para compartir en redes sociales) utilizando determinados widgets. Los propietarios de estos widgets pueden tener acceso a la información sobre su navegación en las páginas de nuestro portal en donde se ubiquen.
        </p>
        <p>
            <b>5. Enlaces a otros sitios</b><br/>
            ASBANC puede proporcionar enlaces a otros portales; si usted accede a ellos deberá de consultar sus respectivas políticas de privacidad y seguridad así como sus términos y condiciones, ya que pueden ser distintas a los que correspondan a los nuestros. ASBANC no será responsable por la privacidad o seguridad de dichos portales.
        </p>
        <p>
            <b>6. Seguridad</b><br/>
            Para proteger la información del portal contra el acceso y uso no autorizado ASBANC utiliza medidas de seguridad que cumplen con la normatividad vigente. Estas medidas pueden incluir protecciones de nuestros servidores y la protección de archivos, así como la supervisión de nuestros proveedores de servicios para garantizar la confidencialidad y seguridad de la información.
        </p>
        <template #modal-footer>
            <b-button
                variant="primary"
                size="sm"
                class="float-right"
                @click="$bvModal.hide('modal-terminos')"
            >
                Aceptar
            </b-button>
        </template>
    </b-modal>
</template>