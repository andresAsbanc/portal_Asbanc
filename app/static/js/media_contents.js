const MediaContents = function () {
    this.initialize();
    django.jQuery('.module h2').first().show();

    setTimeout(
        function () {
            var new_form = $('#new_form')
            if (new_form.length > 0) {
                django.jQuery('.ui-sortable thead').first().hide();
                Utils.prototype.HideAddRow();
            }
        }, 1000);

};

MediaContents.prototype.HideButton = function () {
    var eventwebinar_form = $('#eventwebinar_form')

    if (eventwebinar_form.length > 0) {
        $('.submit-row').children().eq(2).hide();
    }
}

MediaContents.prototype.HideFields = function () {
    $('.field-tagging_first').hide();
    $('.field-tagging_benefit').hide();
    $('.field-tagging_second').hide();
    $('.field-tagging_structure').hide();
    $('.field-tagging').hide();
    $('.field-template').hide();
}

MediaContents.prototype.TagInput = function () {
    var tagging_first_input = $('#id_webinarregister_set-0-tagging_first_input, #id_eventinformation_set-0-tagging_first_input')
    var tagging_second_input = $('#id_webinarregister_set-0-tagging_second_input, #id_eventinformation_set-0-tagging_second_input')
    var tagging_input = $('#id_webinardetail_set-0-tagging_input, #id_eventinformation_set-0-tagging_input')

    if (tagging_first_input.length > 0) {
        tagging_first_input.tagsInput();
    }
    if (tagging_second_input.length > 0) {
        tagging_second_input.tagsInput();
    }
    if (tagging_input.length > 0) {
        tagging_input.tagsInput();
    }
}

MediaContents.prototype.LoadValuesTagsInput = function () {
    var tagging_first = $('#id_webinarregister_set-0-tagging_first_input, #id_eventinformation_set-0-tagging_first_input')
    if (tagging_first.length > 0) {
        tagging_first.importTags(tagging_first.parent().parent().prev().children().find('input').val())
    }

    var tagging_second = $('#id_webinarregister_set-0-tagging_second_input, #id_eventinformation_set-0-tagging_second_input')
    if (tagging_second.length > 0) {
        tagging_second.importTags(tagging_second.parent().parent().prev().children().find('input').val())
    }

    var tagging = $('#id_webinardetail_set-0-tagging_input, #id_eventinformation_set-0-tagging_input')
    if (tagging.length > 0) {
        tagging.importTags(tagging.parent().parent().prev().children().find('input').val())
    }

}

MediaContents.prototype.AssignDataTagInput = function (value) {
    value.parent().parent().prev().children().find('input').val(value.val())
}

MediaContents.prototype.DisableField = function () {
    var list_type_value = $('.field-type select');
    var list_url = $('.field-url');
    var list_file = $('.field-file');
    var list_image_desktop = $('.field-image_desktop');
    var list_image_mobile = $('.field-image_mobile');
    try {

        // remove id_type from array
        if(list_type_value.length >=1){
            if (list_type_value[0].id === 'id_type'){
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

MediaContents.prototype.ReplaceErrorText = function () {
    var text = $('.field-file .errorlist').text();
    text = text.replace('File type ', 'Archivo de Tipo ').replace(' is not allowed. Allowed types are: ', ' no esta permitido. El archivo permitido es de tipo ')
    $('.field-file .errorlist').text(text);
}

MediaContents.prototype.HideSubmitRow = function (){
    $('.submit-row input').eq(2).hide();
}

MediaContents.prototype.initialize = function () {
    const self = this;
    self.handler();
    self.HideButton();
    self.TagInput();
    self.LoadValuesTagsInput();
    self.HideFields();
    self.ReplaceErrorText();
    self.HideSubmitRow();
};

MediaContents.prototype.handler = function () {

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

    django.jQuery('#webinar_form, #event_form').on('submit', function (e) {

        var tagging_first = $('#id_webinarregister_set-0-tagging_first_input, #id_eventinformation_set-0-tagging_first_input')
        if (tagging_first.val() === '') {
            var text = 'El campo "Sección 1 - Viñetas" no debe estar vacío'
            if ($('#event_form').length > 0) {
                text = 'El campo "Beneficios - Viñetas" no debe estar vacío'
            }
            Swal.fire({
                icon: 'error',
                title: 'Oops...',
                text: text,
            })
            e.preventDefault();
            return false
        } else {
            MediaContents.prototype.AssignDataTagInput(tagging_first);
        }

        var tagging_second = $('#id_webinarregister_set-0-tagging_second_input, #id_eventinformation_set-0-tagging_second_input')
        if (tagging_second.val() === '') {
            var text = 'El campo "Sección 2 - Viñetas" no debe estar vacío'
            if ($('#event_form').length > 0) {
                text = 'El campo "Estructura - Viñetas" no debe estar vacío'
            }
            Swal.fire({
                icon: 'error',
                title: 'Oops...',
                text: text,
            })
            e.preventDefault();
            return false
        } else {
            MediaContents.prototype.AssignDataTagInput(tagging_second);
        }

        var tagging = $('#id_webinardetail_set-0-tagging_input, #id_eventinformation_set-0-tagging_input')
        if (tagging.val() === '') {
            Swal.fire({
                icon: 'error',
                title: 'Oops...',
                text: 'El campo "Dirigido a" no debe estar vacío',
            })
            e.preventDefault();
            return false
        } else {
            MediaContents.prototype.AssignDataTagInput(tagging);
        }

    })

    django.jQuery('#theme_form').on('submit', function (e) {
        var event = $('#id_event').is(":checked")
        var webinar = $('#id_webinar').is(":checked")

        if (event === false && webinar === false) {
            Swal.fire({
                icon: 'error',
                title: 'Oops...',
                text: 'Debe seleccionar evento o webinar',
            })
            e.preventDefault();
            return false
        }

    })

};

$(function () {
    new MediaContents();
});

