const Services = function () {
    this.initialize();
    django.jQuery('.module h2').first().show();

    setTimeout(
        function () {
            django.jQuery('.ui-sortable thead').first().hide();
            Utils.prototype.HideAddRow();
        }, 1000);

};

Services.prototype.DisableField = function () {
    var list_type_value = $('.field-type select');
    var list_url = $('.field-url');
    var list_file = $('.field-file');
    var list_image_desktop = $('.field-image_desktop');
    var list_image_mobile = $('.field-image_mobile');
    try {
        // remove id_type from array
        if (list_type_value.length >= 1) {
            if (list_type_value[0].id === 'id_type') {
                list_type_value = list_type_value.toArray();
                list_type_value.shift();
            }
        }

        var i;
        for (i = 0; i < list_type_value.length; i++) {
            var type_value = list_type_value[i].value;

            if (type_value === 'URL' || type_value === '') {
                if (list_file[i] !== undefined) {
                    list_file[i].style.display = "none";
                }
                if (list_image_desktop[i] !== undefined) {
                    list_image_desktop[i].style.display = "none";
                }
                if (list_image_mobile[i] !== undefined) {
                    list_image_mobile[i].style.display = "none";
                }
                if (list_url[i] !== undefined) {
                    list_url[i].style.display = "";
                }
            } else if (type_value === 'IMAGE' || type_value === 'VIDEO') {
                if (list_file[i] !== undefined) {
                    list_file[i].style.display = "";
                }
                if (list_image_desktop[i] !== undefined) {
                    list_image_desktop[i].style.display = "";
                }
                if (list_image_mobile[i] !== undefined) {
                    list_image_mobile[i].style.display = "";
                }
                if (list_url[i] !== undefined) {
                    list_url[i].style.display = "none";
                }
            }

        }
    } catch (e) {
        console.log(e)
    }
}

Services.prototype.ReplaceErrorText = function () {
    var text = $('.field-file .errorlist').text();
    text = text.replace('File type ', 'Archivo de Tipo ').replace(' is not allowed. Allowed types are: ', ' no esta permitido. El archivo permitido es de tipo ')
    $('.field-file .errorlist').text(text);
}

Services.prototype.HideFields = function () {
    $('.field-template').hide();
}

Services.prototype.ShowFields = function () {
    $('.field-file').show();
}
Services.prototype.HideSubmitRow = function () {
    $('.submit-row input').eq(2).hide();
}

Services.prototype.ReplaceSuccessMessage = function () {
    let url = $('.success a').attr('href');
    $('.success a').attr('href', url + '?action=edit')
}

Services.prototype.initialize = function () {

    const self = this;
    self.handler();
    self.HideFields();
    self.ReplaceErrorText();
    self.ShowFields();
    self.HideSubmitRow();
    self.ReplaceSuccessMessage();
};

Services.prototype.handler = function () {


    $('body').on('change', '.field-type select', function (e) {
        var value = this.value
        var parent = $('#' + this.id).parent().parent()

        if (value === 'URL') {
            parent.next().next().hide();
            parent.next().next().next().hide();
            parent.next().next().find('input').val('');
            parent.next().show();
        } else if (value === 'IMAGE' || value === 'VIDEO') {
            parent.next().hide();
            parent.next().next().show();
            parent.next().next().next().show();
            parent.next().find('input').val('');
        }
    })


    $('body').on('click', '.template-click', function (e) {
        $('.template-click').css('box-shadow', '0 5px 10px rgb(0 0 0 / 80%)')
        var template = $('#id_template')
        template.val(this.children[0].id.split('-')[1]);
        template.trigger('change');
        this.style.boxShadow = '0 5px 10px rgb(46 247 192 / 80%)';
    })

};

$(function () {
    new Services();
});

