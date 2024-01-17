<template>
    <b-modal id="modal-politicas" hide-header scrollable>
        <h6>Políticas de privacidad</h6>
        <p>
            <b>Protección de privacidad</b><br/>
            Esta política de privacidad aplica a cualquier visitante del portal de Asociación de bancos en adelante ASBANC. Al visitar nuestro portal usted acepta y consiente la recolección de datos, usos y prácticas compartidas en esta política. Asimismo, describe la manera en que el portal puede recopilar, utilizar y compartir información proporcionada por usted o sobre su persona.
        </p>
        <p>
            <b>Información no personal</b><br/>
            Cuando nos visita, ASBANC puede recolectar y hacer uso de  información que no revele su identidad específica o que no se relacione directamente con el individuo, por ejemplo: información del navegador, información recolectada a través de cookies, etiquetas de pixeles u otras tecnologías, información demográfica o alguna otra.
        </p>
        <p>
            <b>Protección de Datos Personales</b><br/>
            ASBANC recopila su información personal, tales como nombres, correos electrónicos y direcciones IP, para cumplir con los fines que se detallan más adelante, por medio de formularios físicos, formularios virtuales contenidos en la página web de ASBANC, hasta que se cumplan las finalidades de tratamiento o usted decida revocar su consentimiento.
            <br/><br/>
            Su información será almacenada por el tiempo necesario para cumplir las finalidades de gestionar las actividades promovidas por nuestra parte, en nuestro Banco de Datos Personales de Participantes y Usuarios (Código RNPDP-PJP N° 7980), el cual se encuentra debidamente inscrito, conforme a la ley de protección de datos personales vigente en la República del Perú.
            <br/><br/>
            ASBANC le informa que usted tiene el derecho de ejercer sus derechos de acceso, rectificación, cancelación y oposición dirigiéndose a la dirección de correo electrónico contactenos@asbanc.com.pe.
            <br/><br/>
            Los datos personales de los usuarios y visitantes del portal de ASBANC deben ser manejados únicamente por el personal autorizado cuya intervención sea necesaria para la finalidad del servicio y con sujeción a las políticas institucionales de confidencialidad de ASBANC.
        </p>
        <p>
            <b>Tratamiento de los datos personales de menores de edad</b><br/>
            ASBANC sólo utiliza los datos personales de menores de edad con el previo consentimiento de sus padres, tutores o representantes legales. Si algún menor de edad ingresa sus datos personales a través de nuestro portal, deberá solicitar el permiso correspondiente a sus padres, tutores o representantes legales, quienes serán considerados responsables de todos los actos realizados por los menores a su cargo.
        </p>
        <template #modal-footer>
            <b-button
                variant="primary"
                size="sm"
                class="float-right"
                @click="$bvModal.hide('modal-politicas')"
            >
                Aceptar
            </b-button>
        </template>
    </b-modal>
</template>