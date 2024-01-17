const Utils = function () {
    this.initialize();
};

Utils.prototype.ConverStringToDate = function (dateString) {

    var dateParts = dateString.split("/");

    return Date.parse(dateParts[2] + '-' + dateParts[1] + '-' + dateParts[0])
}

Utils.prototype.ReplaceErrorText = function () {

    var error_list = $('.errorlist')
    for (var i = 0; i < error_list.length; i++) {
        var text = error_list.eq(i).text()
        text = text.replace('File type ', 'Archivo de Tipo ').replace(' is not allowed. Allowed types are: ', ' no esta permitido. El archivo permitido es de tipo ').replace('Ensure at most', 'Asegúrate como máximo').replace('files are uploaded (received', 'archivos fueron cargados (recibio').replace('File', 'Archivo').replace('exceeded maximum upload size', 'muy pesado para cargarlo.')
        error_list.eq(i).text(text)
    }
}

Utils.prototype.AutoCompleteOff = function () {

    $(document).ready(function () {

        $('input').attr('autocomplete', 'nope');
        $('.form-row input').attr('readonly', 'readonly');
        $('.form-row input').attr('onfocus', "this.removeAttribute('readonly');");
        $('.form-row input').attr('onblur', "this.setAttribute('readonly', 'readonly');");

        var getUrl = window.location;
        if (String(getUrl.pathname).includes('add') || String(getUrl.pathname).includes('change')) {

        } else {
            $('.form-row input').val('');
        }
        $('form').attr('autocomplete', 'off');
        $('input').blur();
    });
}

Utils.prototype.ajax = function (url, data, method, crf_token) {
    var self = this;
    if (typeof data == "undefined" && method == "post") {
        data = JSON.stringify({});
    } else if (method == 'DELETE') {
        data = JSON.stringify({});
    }
    var promise = $.ajax({
        async: false,
        type: method,
        url: url,
        dataType: "json",
        data: data,
        headers: {"X-CSRFToken": crf_token},
    });

    promise.fail(function (jqXHR, textStatus, errorThrown) {
        alert("Ocurrió un error consultando el servicio.");
    });

    return promise;
};

Utils.prototype.CloseAllInline = function () {
    var delete_elements = document.getElementsByClassName('inline-deletelink')
    for (var i = 0; i < delete_elements.length; i++) {
        document.getElementsByClassName('inline-deletelink')[0].click()
    }
}

Utils.prototype.DeleteOldRegister = function (second) {
    if (second === true) {
        $('.delete input').click();
    }
}

Utils.prototype.HideAddRow = function () {
    $('.add-row').hide();
}


Utils.prototype.ChooseTemplate = function (second) {
    let template = $('.field-template select').val();
    Utils.prototype.CloseAllInline();
    if (template === '1') {
        $('#contenttextfirstbanked_set-group, #contenttextfirstnobanked_set-group, #contenttextfirstbankingreports_set-group, #contenttextfirstservices_set-group, #contenttextfirstnew_set-group').fadeIn();
        $('#contentgalleryfirstbanked_set-group, #contentgalleryfirstnobanked_set-group,  #contentgalleryfirstbankingreports_set-group, #contentgalleryfirstservices_set-group, #contentgalleryfirstnew_set-group').fadeOut();
        $('#contenttextimagefirstbanked_set-group, #contenttextimagefirstnobanked_set-group, #contenttextimagefirstbankingreports_set-group, #contenttextimagefirstservices_set-group, #contenttextimagefirstnew_set-group').fadeIn();
        $('#contenttextsecondbanked_set-group, #contenttextsecondnobanked_set-group, #contenttextsecondbankingreports_set-group, #contenttextsecondservices_set-group, #contenttextsecondnew_set-group').fadeOut();
        $('#contentgallerysecondbanked_set-group, #contentgallerysecondnobanked_set-group, #contentgallerysecondbankingreports_set-group, #contentgallerysecondservices_set-group, #contentgallerysecondnew_set-group').fadeOut();
        $('#contentimagetextbanked_set-group, #contentimagetextnobanked_set-group, #contentimagetextbankingreports_set-group, #contentimagetextservices_set-group, #contentimagetextnew_set-group').fadeOut();
        $('#contenttextimagesecondbanked_set-group, #contenttextimagesecondnobanked_set-group, #contenttextimagesecondbankingreports_set-group, #contenttextimagesecondservices_set-group, #contenttextimagesecondnew_set-group').fadeOut();
        $('#contenttextthirdbanked_set-group, #contenttextthirdnobanked_set-group, #contenttextthirdbankingreports_set-group, #contenttextthirdservices_set-group, #contenttextthirdnew_set-group').fadeOut();
        $('#contentgallerythirdbanked_set-group, #contentgallerythirdnobanked_set-group, #contentgallerythirdbankingreports_set-group, #contentgallerythirdservices_set-group, #contentgallerythirdnew_set-group').fadeOut();
        $('#contenttitletextfourthbanked_set-group, #contenttitletextfourthnobanked_set-group, #contenttitletextfourthbankingreports_set-group, #contenttitletextfourthservices_set-group, #contenttitletextfourthnew_set-group').fadeOut();
        $('#contenttextfourthbanked_set-group, #contenttextfourthnobanked_set-group, #contenttextfourthbankingreports_set-group, #contenttextfourthservices_set-group, #contenttextfourthnew_set-group').fadeOut();
        $('#contentgalleryfourthbanked_set-group, #contentgalleryfourthnobanked_set-group, #contentgalleryfourthbankingreports_set-group, #contentgalleryfourthservices_set-group, #contentgalleryfourthnew_set-group').fadeOut();
        $('#contenttextfifthbanked_set-group, #contenttextfifthnobanked_set-group, #contenttextfifthbankingreports_set-group, #contenttextfifthservices_set-group, #contenttextfifthnew_set-group').fadeOut();
        $('#contentgalleryfifthbanked_set-group, #contentgalleryfifthnobanked_set-group, #contentgalleryfifthbankingreports_set-group, #contentgalleryfifthservices_set-group, #contentgalleryfifthnew_set-group').fadeOut();
        $('#contenttextsixthbanked_set-group, #contenttextsixthnobanked_set-group, #contenttextsixthbankingreports_set-group,  #contenttextsixthservices_set-group,  #contenttextsixthnew_set-group').fadeOut();
        $('#contenttextseventhbanked_set-group, #contenttextseventhnobanked_set-group, #contenttextseventhbankingreports_set-group, #contenttextseventhservices_set-group, #contenttextseventhnew_set-group').fadeOut();

        // activate extra row
        setTimeout(
            function () {
                if (second === true) {
                    // Hide Carrousel New
                    var content_media_first_new = $('#contentmediafirstnew_set-group')
                    if (content_media_first_new.length > 0) {
                        content_media_first_new.fadeOut();
                        django.jQuery('.ui-sortable thead').first().hide();
                    }

                    var content_text_first = $('#contenttextfirstbanked_set-group, #contenttextfirstnobanked_set-group, #contenttextfirstbankingreports_set-group, #contenttextfirstservices_set-group, #contenttextfirstnew_set-group').find('.add-row')
                    if (content_text_first.length > 0) {
                        content_text_first.children()[0].click()
                    }

                    var content_text_image_first = $('#contenttextimagefirstbanked_set-group, #contenttextimagefirstnobanked_set-group, #contenttextimagefirstbankingreports_set-group, #contenttextimagefirstservices_set-group, #contenttextimagefirstnew_set-group').find('.add-row')
                    if (content_text_image_first.length > 0) {
                        content_text_image_first.children()[0].click()
                    }
                }

            }, 1000, second);

    } else if (template === '2') {
        $('#contenttextfirstbanked_set-group, #contenttextfirstnobanked_set-group, #contenttextfirstbankingreports_set-group, #contenttextfirstservices_set-group, #contenttextfirstnew_set-group').fadeIn();
        $('#contentgalleryfirstbanked_set-group, #contentgalleryfirstnobanked_set-group,  #contentgalleryfirstbankingreports_set-group, #contentgalleryfirstservices_set-group, #contentgalleryfirstnew_set-group').fadeIn();
        $('#contenttextimagefirstbanked_set-group, #contenttextimagefirstnobanked_set-group, #contenttextimagefirstbankingreports_set-group, #contenttextimagefirstservices_set-group, #contenttextimagefirstnew_set-group').fadeOut();
        $('#contenttextsecondbanked_set-group, #contenttextsecondnobanked_set-group, #contenttextsecondbankingreports_set-group, #contenttextsecondservices_set-group, #contenttextsecondnew_set-group').fadeIn();
        $('#contentgallerysecondbanked_set-group, #contentgallerysecondnobanked_set-group, #contentgallerysecondbankingreports_set-group, #contentgallerysecondservices_set-group, #contentgallerysecondnew_set-group').fadeOut();
        $('#contentimagetextbanked_set-group, #contentimagetextnobanked_set-group, #contentimagetextbankingreports_set-group, #contentimagetextservices_set-group, #contentimagetextnew_set-group').fadeOut();
        $('#contenttextimagesecondbanked_set-group, #contenttextimagesecondnobanked_set-group, #contenttextimagesecondbankingreports_set-group, #contenttextimagesecondservices_set-group, #contenttextimagesecondnew_set-group').fadeOut();
        $('#contenttextthirdbanked_set-group, #contenttextthirdnobanked_set-group, #contenttextthirdbankingreports_set-group, #contenttextthirdservices_set-group, #contenttextthirdnew_set-group').fadeOut();
        $('#contentgallerythirdbanked_set-group, #contentgallerythirdnobanked_set-group, #contentgallerythirdbankingreports_set-group, #contentgallerythirdservices_set-group, #contentgallerythirdnew_set-group').fadeOut();
        $('#contenttitletextfourthbanked_set-group, #contenttitletextfourthnobanked_set-group, #contenttitletextfourthbankingreports_set-group, #contenttitletextfourthservices_set-group, #contenttitletextfourthnew_set-group').fadeOut();
        $('#contenttextfourthbanked_set-group, #contenttextfourthnobanked_set-group, #contenttextfourthbankingreports_set-group, #contenttextfourthservices_set-group, #contenttextfourthnew_set-group').fadeOut();
        $('#contentgalleryfourthbanked_set-group, #contentgalleryfourthnobanked_set-group, #contentgalleryfourthbankingreports_set-group, #contentgalleryfourthservices_set-group, #contentgalleryfourthnew_set-group').fadeOut();
        $('#contenttextfifthbanked_set-group, #contenttextfifthnobanked_set-group, #contenttextfifthbankingreports_set-group, #contenttextfifthservices_set-group, #contenttextfifthnew_set-group').fadeOut();
        $('#contentgalleryfifthbanked_set-group, #contentgalleryfifthnobanked_set-group, #contentgalleryfifthbankingreports_set-group, #contentgalleryfifthservices_set-group, #contentgalleryfifthnew_set-group').fadeOut();
        $('#contenttextsixthbanked_set-group, #contenttextsixthnobanked_set-group, #contenttextsixthbankingreports_set-group,  #contenttextsixthservices_set-group,  #contenttextsixthnew_set-group').fadeOut();
        $('#contenttextseventhbanked_set-group, #contenttextseventhnobanked_set-group, #contenttextseventhbankingreports_set-group, #contenttextseventhservices_set-group, #contenttextseventhnew_set-group').fadeOut();

        // activate extra row
        setTimeout(
            function () {
                if (second === true) {
                    // Hide Carrousel New
                    var content_media_first_new = $('#contentmediafirstnew_set-group')
                    if (content_media_first_new.length > 0) {
                        content_media_first_new.fadeOut();
                        django.jQuery('.ui-sortable thead').first().hide();
                    }

                    var content_text_first = $('#contenttextfirstbanked_set-group, #contenttextfirstnobanked_set-group, #contenttextfirstbankingreports_set-group, #contenttextfirstservices_set-group, #contenttextfirstnew_set-group').find('.add-row')
                    if (content_text_first.length > 0) {
                        content_text_first.children()[0].click()
                    }

                    var content_gallery_first = $('#contentgalleryfirstbanked_set-group, #contentgalleryfirstnobanked_set-group,  #contentgalleryfirstbankingreports_set-group, #contentgalleryfirstservices_set-group, #contentgalleryfirstnew_set-group').find('.add-row')
                    if (content_gallery_first.length > 0) {
                        content_gallery_first.children()[0].click()
                    }

                    var content_text_second = $('#contenttextsecondbanked_set-group, #contenttextsecondnobanked_set-group, #contenttextsecondbankingreports_set-group, #contenttextsecondservices_set-group, #contenttextsecondnew_set-group').find('.add-row')
                    if (content_text_second.length > 0) {
                        content_text_second.children()[0].click()
                        content_text_second.children()[0].click()
                        content_text_second.children()[0].click()
                    }
                }

            }, 1000, second);

    } else if (template === '3') {
        $('#contenttextfirstbanked_set-group, #contenttextfirstnobanked_set-group, #contenttextfirstbankingreports_set-group, #contenttextfirstservices_set-group, #contenttextfirstnew_set-group').fadeIn();
        $('#contentgalleryfirstbanked_set-group, #contentgalleryfirstnobanked_set-group,  #contentgalleryfirstbankingreports_set-group, #contentgalleryfirstservices_set-group, #contentgalleryfirstnew_set-group').fadeIn();
        $('#contenttextimagefirstbanked_set-group, #contenttextimagefirstnobanked_set-group, #contenttextimagefirstbankingreports_set-group, #contenttextimagefirstservices_set-group, #contenttextimagefirstnew_set-group').fadeOut();
        $('#contenttextsecondbanked_set-group, #contenttextsecondnobanked_set-group, #contenttextsecondbankingreports_set-group, #contenttextsecondservices_set-group, #contenttextsecondnew_set-group').fadeIn();
        $('#contentgallerysecondbanked_set-group, #contentgallerysecondnobanked_set-group, #contentgallerysecondbankingreports_set-group, #contentgallerysecondservices_set-group, #contentgallerysecondnew_set-group').fadeOut();
        $('#contentimagetextbanked_set-group, #contentimagetextnobanked_set-group, #contentimagetextbankingreports_set-group, #contentimagetextservices_set-group, #contentimagetextnew_set-group').fadeOut();
        $('#contenttextimagesecondbanked_set-group, #contenttextimagesecondnobanked_set-group, #contenttextimagesecondbankingreports_set-group, #contenttextimagesecondservices_set-group, #contenttextimagesecondnew_set-group').fadeOut();
        $('#contenttextthirdbanked_set-group, #contenttextthirdnobanked_set-group, #contenttextthirdbankingreports_set-group, #contenttextthirdservices_set-group, #contenttextthirdnew_set-group').fadeOut();
        $('#contentgallerythirdbanked_set-group, #contentgallerythirdnobanked_set-group, #contentgallerythirdbankingreports_set-group, #contentgallerythirdservices_set-group, #contentgallerythirdnew_set-group').fadeOut();
        $('#contenttitletextfourthbanked_set-group, #contenttitletextfourthnobanked_set-group, #contenttitletextfourthbankingreports_set-group, #contenttitletextfourthservices_set-group, #contenttitletextfourthnew_set-group').fadeOut();
        $('#contenttextfourthbanked_set-group, #contenttextfourthnobanked_set-group, #contenttextfourthbankingreports_set-group, #contenttextfourthservices_set-group, #contenttextfourthnew_set-group').fadeOut();
        $('#contentgalleryfourthbanked_set-group, #contentgalleryfourthnobanked_set-group, #contentgalleryfourthbankingreports_set-group, #contentgalleryfourthservices_set-group, #contentgalleryfourthnew_set-group').fadeOut();
        $('#contenttextfifthbanked_set-group, #contenttextfifthnobanked_set-group, #contenttextfifthbankingreports_set-group, #contenttextfifthservices_set-group, #contenttextfifthnew_set-group').fadeOut();
        $('#contentgalleryfifthbanked_set-group, #contentgalleryfifthnobanked_set-group, #contentgalleryfifthbankingreports_set-group, #contentgalleryfifthservices_set-group, #contentgalleryfifthnew_set-group').fadeOut();
        $('#contenttextsixthbanked_set-group, #contenttextsixthnobanked_set-group, #contenttextsixthbankingreports_set-group,  #contenttextsixthservices_set-group,  #contenttextsixthnew_set-group').fadeOut();
        $('#contenttextseventhbanked_set-group, #contenttextseventhnobanked_set-group, #contenttextseventhbankingreports_set-group, #contenttextseventhservices_set-group, #contenttextseventhnew_set-group').fadeOut();

        // activate extra row
        setTimeout(
            function () {
                if (second === true) {
                    // Hide Carrousel New
                    var content_media_first_new = $('#contentmediafirstnew_set-group')
                    if (content_media_first_new.length > 0) {
                        content_media_first_new.fadeOut();
                        django.jQuery('.ui-sortable thead').first().hide();
                    }

                    // $('#contenttextfirstbanked_set-group, #contenttextfirstnobanked_set-group, #contenttextfirstbankingreports_set-group, #contenttextfirstservices_set-group, #contenttextfirstnew_set-group').find('.add-row').children()[0].click()
                    // $('#contentgalleryfirstbanked_set-group, #contentgalleryfirstnobanked_set-group,  #contentgalleryfirstbankingreports_set-group, #contentgalleryfirstservices_set-group, #contentgalleryfirstnew_set-group').find('.add-row').children()[0].click()

                    var content_text_first = $('#contenttextfirstbanked_set-group, #contenttextfirstnobanked_set-group, #contenttextfirstbankingreports_set-group, #contenttextfirstservices_set-group, #contenttextfirstnew_set-group').find('.add-row')
                    if (content_text_first.length > 0) {
                        content_text_first.children()[0].click()
                    }

                    var content_gallery_first = $('#contentgalleryfirstbanked_set-group, #contentgalleryfirstnobanked_set-group,  #contentgalleryfirstbankingreports_set-group, #contentgalleryfirstservices_set-group, #contentgalleryfirstnew_set-group').find('.add-row')
                    if (content_gallery_first.length > 0) {
                        content_gallery_first.children()[0].click()
                    }

                    var object_to_add = $('#contenttextsecondbanked_set-group, #contenttextsecondnobanked_set-group, #contenttextsecondbankingreports_set-group, #contenttextsecondservices_set-group, #contenttextsecondnew_set-group').find('.add-row')
                    if (object_to_add.length > 0) {
                        try {
                            object_to_add.children()[0].click()
                            object_to_add.children()[0].click()
                        } catch (e) {
                        }
                    }
                }
            }, 1000, second);

    } else if (template === '4') {
        $('#contenttextfirstbanked_set-group, #contenttextfirstnobanked_set-group, #contenttextfirstbankingreports_set-group, #contenttextfirstservices_set-group, #contenttextfirstnew_set-group').fadeIn();
        $('#contentgalleryfirstbanked_set-group, #contentgalleryfirstnobanked_set-group,  #contentgalleryfirstbankingreports_set-group, #contentgalleryfirstservices_set-group, #contentgalleryfirstnew_set-group').fadeIn();
        $('#contenttextimagefirstbanked_set-group, #contenttextimagefirstnobanked_set-group, #contenttextimagefirstbankingreports_set-group, #contenttextimagefirstservices_set-group, #contenttextimagefirstnew_set-group').fadeOut();
        $('#contenttextsecondbanked_set-group, #contenttextsecondnobanked_set-group, #contenttextsecondbankingreports_set-group, #contenttextsecondservices_set-group, #contenttextsecondnew_set-group').fadeIn();
        $('#contentgallerysecondbanked_set-group, #contentgallerysecondnobanked_set-group, #contentgallerysecondbankingreports_set-group, #contentgallerysecondservices_set-group, #contentgallerysecondnew_set-group').fadeIn();
        $('#contentimagetextbanked_set-group, #contentimagetextnobanked_set-group, #contentimagetextbankingreports_set-group, #contentimagetextservices_set-group, #contentimagetextnew_set-group').fadeOut();
        $('#contenttextimagesecondbanked_set-group, #contenttextimagesecondnobanked_set-group, #contenttextimagesecondbankingreports_set-group, #contenttextimagesecondservices_set-group, #contenttextimagesecondnew_set-group').fadeOut();
        $('#contenttextthirdbanked_set-group, #contenttextthirdnobanked_set-group, #contenttextthirdbankingreports_set-group, #contenttextthirdservices_set-group, #contenttextthirdnew_set-group').fadeIn();
        $('#contentgallerythirdbanked_set-group, #contentgallerythirdnobanked_set-group, #contentgallerythirdbankingreports_set-group, #contentgallerythirdservices_set-group, #contentgallerythirdnew_set-group').fadeOut();
        $('#contenttitletextfourthbanked_set-group, #contenttitletextfourthnobanked_set-group, #contenttitletextfourthbankingreports_set-group, #contenttitletextfourthservices_set-group, #contenttitletextfourthnew_set-group').fadeOut();
        $('#contenttextfourthbanked_set-group, #contenttextfourthnobanked_set-group, #contenttextfourthbankingreports_set-group, #contenttextfourthservices_set-group, #contenttextfourthnew_set-group').fadeIn();
        $('#contentgalleryfourthbanked_set-group, #contentgalleryfourthnobanked_set-group, #contentgalleryfourthbankingreports_set-group, #contentgalleryfourthservices_set-group, #contentgalleryfourthnew_set-group').fadeOut();
        $('#contenttextfifthbanked_set-group, #contenttextfifthnobanked_set-group, #contenttextfifthbankingreports_set-group, #contenttextfifthservices_set-group, #contenttextfifthnew_set-group').fadeOut();
        $('#contentgalleryfifthbanked_set-group, #contentgalleryfifthnobanked_set-group, #contentgalleryfifthbankingreports_set-group, #contentgalleryfifthservices_set-group, #contentgalleryfifthnew_set-group').fadeOut();
        $('#contenttextsixthbanked_set-group, #contenttextsixthnobanked_set-group, #contenttextsixthbankingreports_set-group,  #contenttextsixthservices_set-group,  #contenttextsixthnew_set-group').fadeOut();
        $('#contenttextseventhbanked_set-group, #contenttextseventhnobanked_set-group, #contenttextseventhbankingreports_set-group, #contenttextseventhservices_set-group, #contenttextseventhnew_set-group').fadeOut();

        // activate extra row
        setTimeout(
            function () {

                if (second === true) {
                    // Hide Carrousel New
                    var content_media_first_new = $('#contentmediafirstnew_set-group')
                    if (content_media_first_new.length > 0) {
                        content_media_first_new.fadeOut();
                        django.jQuery('.ui-sortable thead').first().hide();
                    }

                    var content_text_first = $('#contenttextfirstbanked_set-group, #contenttextfirstnobanked_set-group, #contenttextfirstbankingreports_set-group, #contenttextfirstservices_set-group, #contenttextfirstnew_set-group').find('.add-row')
                    var content_gallery_first = $('#contentgalleryfirstbanked_set-group, #contentgalleryfirstnobanked_set-group,  #contentgalleryfirstbankingreports_set-group, #contentgalleryfirstservices_set-group, #contentgalleryfirstnew_set-group').find('.add-row')
                    var content_text_second = $('#contenttextsecondbanked_set-group, #contenttextsecondnobanked_set-group, #contenttextsecondbankingreports_set-group, #contenttextsecondservices_set-group, #contenttextsecondnew_set-group').find('.add-row')
                    var content_gallery_second = $('#contentgallerysecondbanked_set-group, #contentgallerysecondnobanked_set-group, #contentgallerysecondbankingreports_set-group, #contentgallerysecondservices_set-group, #contentgallerysecondnew_set-group').find('.add-row')
                    var content_text_fourth = $('#contenttextfourthbanked_set-group, #contenttextfourthnobanked_set-group, #contenttextfourthbankingreports_set-group, #contenttextfourthservices_set-group, #contenttextfourthnew_set-group').find('.add-row')

                    if (content_text_first.length > 0) {
                        content_text_first.children()[0].click()
                    }

                    if (content_gallery_first.length > 0) {
                        content_gallery_first.children()[0].click()
                    }

                    if (content_text_second.length > 0) {
                        content_text_second.children()[0].click()
                    }

                    if (content_gallery_second.length > 0) {
                        content_gallery_second.children()[0].click()
                    }

                    if (content_text_fourth.length > 0) {
                        content_text_fourth.children()[0].click()
                    }

                    var object_to_add = $('#contenttextthirdbanked_set-group, #contenttextthirdnobanked_set-group, #contenttextthirdbankingreports_set-group, #contenttextthirdservices_set-group, #contenttextthirdnew_set-group').find('.add-row')
                    if (object_to_add.length > 0) {
                        try {
                            object_to_add.children()[0].click()
                            object_to_add.children()[0].click()
                        } catch (e) {
                        }
                    }
                }
            }, 1000, second);

    } else if (template === '5') {
        $('#contenttextfirstbanked_set-group, #contenttextfirstnobanked_set-group, #contenttextfirstbankingreports_set-group, #contenttextfirstservices_set-group, #contenttextfirstnew_set-group').fadeIn();
        $('#contentgalleryfirstbanked_set-group, #contentgalleryfirstnobanked_set-group,  #contentgalleryfirstbankingreports_set-group, #contentgalleryfirstservices_set-group, #contentgalleryfirstnew_set-group').fadeIn();
        $('#contenttextimagefirstbanked_set-group, #contenttextimagefirstnobanked_set-group, #contenttextimagefirstbankingreports_set-group, #contenttextimagefirstservices_set-group, #contenttextimagefirstnew_set-group').fadeIn();
        $('#contenttextsecondbanked_set-group, #contenttextsecondnobanked_set-group, #contenttextsecondbankingreports_set-group, #contenttextsecondservices_set-group, #contenttextsecondnew_set-group').fadeIn();
        $('#contentgallerysecondbanked_set-group, #contentgallerysecondnobanked_set-group, #contentgallerysecondbankingreports_set-group, #contentgallerysecondservices_set-group, #contentgallerysecondnew_set-group').fadeOut();
        $('#contentimagetextbanked_set-group, #contentimagetextnobanked_set-group, #contentimagetextbankingreports_set-group, #contentimagetextservices_set-group, #contentimagetextnew_set-group').fadeIn();
        $('#contenttextimagesecondbanked_set-group, #contenttextimagesecondnobanked_set-group, #contenttextimagesecondbankingreports_set-group, #contenttextimagesecondservices_set-group, #contenttextimagesecondnew_set-group').fadeIn();
        $('#contenttextthirdbanked_set-group, #contenttextthirdnobanked_set-group, #contenttextthirdbankingreports_set-group, #contenttextthirdservices_set-group, #contenttextthirdnew_set-group').fadeIn();
        $('#contentgallerythirdbanked_set-group, #contentgallerythirdnobanked_set-group, #contentgallerythirdbankingreports_set-group, #contentgallerythirdservices_set-group, #contentgallerythirdnew_set-group').fadeIn();
        $('#contenttitletextfourthbanked_set-group, #contenttitletextfourthnobanked_set-group, #contenttitletextfourthbankingreports_set-group, #contenttitletextfourthservices_set-group, #contenttitletextfourthnew_set-group').fadeOut();
        $('#contenttextfourthbanked_set-group, #contenttextfourthnobanked_set-group, #contenttextfourthbankingreports_set-group, #contenttextfourthservices_set-group, #contenttextfourthnew_set-group').fadeIn();
        $('#contentgalleryfourthbanked_set-group, #contentgalleryfourthnobanked_set-group, #contentgalleryfourthbankingreports_set-group, #contentgalleryfourthservices_set-group, #contentgalleryfourthnew_set-group').fadeOut();
        $('#contenttextfifthbanked_set-group, #contenttextfifthnobanked_set-group, #contenttextfifthbankingreports_set-group, #contenttextfifthservices_set-group, #contenttextfifthnew_set-group').fadeOut();
        $('#contentgalleryfifthbanked_set-group, #contentgalleryfifthnobanked_set-group, #contentgalleryfifthbankingreports_set-group, #contentgalleryfifthservices_set-group, #contentgalleryfifthnew_set-group').fadeOut();
        $('#contenttextsixthbanked_set-group, #contenttextsixthnobanked_set-group, #contenttextsixthbankingreports_set-group,  #contenttextsixthservices_set-group,  #contenttextsixthnew_set-group').fadeOut();
        $('#contenttextseventhbanked_set-group, #contenttextseventhnobanked_set-group, #contenttextseventhbankingreports_set-group, #contenttextseventhservices_set-group, #contenttextseventhnew_set-group').fadeOut();
        // activate extra row
        setTimeout(
            function () {
                if (second === true) {
                    // Hide Carrousel New
                    var content_media_first_new = $('#contentmediafirstnew_set-group')
                    if (content_media_first_new.length > 0) {
                        content_media_first_new.fadeOut();
                        django.jQuery('.ui-sortable thead').first().hide();
                    }

                    var content_text_first = $('#contenttextfirstbanked_set-group, #contenttextfirstnobanked_set-group, #contenttextfirstbankingreports_set-group, #contenttextfirstservices_set-group, #contenttextfirstnew_set-group').find('.add-row')
                    var content_gallery_first = $('#contentgalleryfirstbanked_set-group, #contentgalleryfirstnobanked_set-group,  #contentgalleryfirstbankingreports_set-group, #contentgalleryfirstservices_set-group, #contentgalleryfirstnew_set-group').find('.add-row')
                    var content_text_image_first = $('#contenttextimagefirstbanked_set-group, #contenttextimagefirstnobanked_set-group, #contenttextimagefirstbankingreports_set-group, #contenttextimagefirstservices_set-group, #contenttextimagefirstnew_set-group').find('.add-row')
                    var content_text_second = $('#contenttextsecondbanked_set-group, #contenttextsecondnobanked_set-group, #contenttextsecondbankingreports_set-group, #contenttextsecondservices_set-group, #contenttextsecondnew_set-group').find('.add-row')
                    var content_image_text = $('#contentimagetextbanked_set-group, #contentimagetextnobanked_set-group, #contentimagetextbankingreports_set-group, #contentimagetextservices_set-group, #contentimagetextnew_set-group').find('.add-row')
                    var content_text_image_second = $('#contenttextimagesecondbanked_set-group, #contenttextimagesecondnobanked_set-group, #contenttextimagesecondbankingreports_set-group, #contenttextimagesecondservices_set-group, #contenttextimagesecondnew_set-group').find('.add-row')
                    var content_text_third = $('#contenttextthirdbanked_set-group, #contenttextthirdnobanked_set-group, #contenttextthirdbankingreports_set-group, #contenttextthirdservices_set-group, #contenttextthirdnew_set-group').find('.add-row')
                    var content_gallery_third = $('#contentgallerythirdbanked_set-group, #contentgallerythirdnobanked_set-group, #contentgallerythirdbankingreports_set-group, #contentgallerythirdservices_set-group, #contentgallerythirdnew_set-group').find('.add-row')
                    var content_text_fourth = $('#contenttextfourthbanked_set-group, #contenttextfourthnobanked_set-group, #contenttextfourthbankingreports_set-group, #contenttextfourthservices_set-group, #contenttextfourthnew_set-group').find('.add-row')

                    if (content_text_first.length > 0) {
                        content_text_first.children()[0].click()
                    }
                    if (content_gallery_first.length > 0) {
                        content_gallery_first.children()[0].click()
                    }
                    if (content_text_image_first.length > 0) {
                        content_text_image_first.children()[0].click()
                    }
                    if (content_text_second.length > 0) {
                        content_text_second.children()[0].click()
                    }

                    if (content_image_text.length > 0) {
                        content_image_text.children()[0].click()
                    }

                    if (content_text_image_second.length > 0) {
                        content_text_image_second.children()[0].click()
                    }

                    if (content_text_third.length > 0) {
                        content_text_third.children()[0].click()
                    }

                    if (content_gallery_third.length > 0) {
                        content_gallery_third.children()[0].click()
                    }

                    if (content_text_fourth.length > 0) {
                        content_text_fourth.children()[0].click()
                    }
                }
            }, 1000, second);
    } else if (template === '6') {
        $('#contenttextfirstbanked_set-group, #contenttextfirstnobanked_set-group, #contenttextfirstbankingreports_set-group, #contenttextfirstservices_set-group, #contenttextfirstnew_set-group').fadeOut();
        $('#contentgalleryfirstbanked_set-group, #contentgalleryfirstnobanked_set-group,  #contentgalleryfirstbankingreports_set-group, #contentgalleryfirstservices_set-group, #contentgalleryfirstnew_set-group').fadeIn();
        $('#contenttextimagefirstbanked_set-group, #contenttextimagefirstnobanked_set-group, #contenttextimagefirstbankingreports_set-group, #contenttextimagefirstservices_set-group, #contenttextimagefirstnew_set-group').fadeOut();
        $('#contenttextsecondbanked_set-group, #contenttextsecondnobanked_set-group, #contenttextsecondbankingreports_set-group, #contenttextsecondservices_set-group, #contenttextsecondnew_set-group').fadeIn();
        $('#contentgallerysecondbanked_set-group, #contentgallerysecondnobanked_set-group, #contentgallerysecondbankingreports_set-group, #contentgallerysecondservices_set-group, #contentgallerysecondnew_set-group').fadeIn();
        $('#contentimagetextbanked_set-group, #contentimagetextnobanked_set-group, #contentimagetextbankingreports_set-group, #contentimagetextservices_set-group, #contentimagetextnew_set-group').fadeOut();
        $('#contenttextimagesecondbanked_set-group, #contenttextimagesecondnobanked_set-group, #contenttextimagesecondbankingreports_set-group, #contenttextimagesecondservices_set-group, #contenttextimagesecondnew_set-group').fadeOut();
        $('#contenttextthirdbanked_set-group, #contenttextthirdnobanked_set-group, #contenttextthirdbankingreports_set-group, #contenttextthirdservices_set-group, #contenttextthirdnew_set-group').fadeIn();
        $('#contentgallerythirdbanked_set-group, #contentgallerythirdnobanked_set-group, #contentgallerythirdbankingreports_set-group, #contentgallerythirdservices_set-group, #contentgallerythirdnew_set-group').fadeIn();
        $('#contenttitletextfourthbanked_set-group, #contenttitletextfourthnobanked_set-group, #contenttitletextfourthbankingreports_set-group, #contenttitletextfourthservices_set-group, #contenttitletextfourthnew_set-group').fadeIn();
        $('#contenttextfourthbanked_set-group, #contenttextfourthnobanked_set-group, #contenttextfourthbankingreports_set-group, #contenttextfourthservices_set-group, #contenttextfourthnew_set-group').fadeIn();
        $('#contentgalleryfourthbanked_set-group, #contentgalleryfourthnobanked_set-group, #contentgalleryfourthbankingreports_set-group, #contentgalleryfourthservices_set-group, #contentgalleryfourthnew_set-group').fadeIn();
        $('#contenttextfifthbanked_set-group, #contenttextfifthnobanked_set-group, #contenttextfifthbankingreports_set-group, #contenttextfifthservices_set-group, #contenttextfifthnew_set-group').fadeIn();
        $('#contentgalleryfifthbanked_set-group, #contentgalleryfifthnobanked_set-group, #contentgalleryfifthbankingreports_set-group, #contentgalleryfifthservices_set-group, #contentgalleryfifthnew_set-group').fadeIn();
        $('#contenttextsixthbanked_set-group, #contenttextsixthnobanked_set-group, #contenttextsixthbankingreports_set-group,  #contenttextsixthservices_set-group,  #contenttextsixthnew_set-group').fadeIn();
        $('#contenttextseventhbanked_set-group, #contenttextseventhnobanked_set-group, #contenttextseventhbankingreports_set-group, #contenttextseventhservices_set-group, #contenttextseventhnew_set-group').fadeIn();

        // activate extrarow
        setTimeout(
            function () {
                if (second === true) {
                    // Hide Carrousel New
                    var content_media_first_new = $('#contentmediafirstnew_set-group')
                    if (content_media_first_new.length > 0) {
                        content_media_first_new.fadeOut();
                        django.jQuery('.ui-sortable thead').first().hide();
                    }

                    var content_gallery_first = $('#contentgalleryfirstbanked_set-group, #contentgalleryfirstnobanked_set-group,  #contentgalleryfirstbankingreports_set-group, #contentgalleryfirstservices_set-group, #contentgalleryfirstnew_set-group').find('.add-row')
                    var content_text_second = $('#contenttextsecondbanked_set-group, #contenttextsecondnobanked_set-group, #contenttextsecondbankingreports_set-group, #contenttextsecondservices_set-group, #contenttextsecondnew_set-group').find('.add-row')
                    var content_gallery_second = $('#contentgallerysecondbanked_set-group, #contentgallerysecondnobanked_set-group, #contentgallerysecondbankingreports_set-group, #contentgallerysecondservices_set-group, #contentgallerysecondnew_set-group').find('.add-row')
                    var content_image_text = $('#contentimagetextbanked_set-group, #contentimagetextnobanked_set-group, #contentimagetextbankingreports_set-group, #contentimagetextservices_set-group, #contentimagetextnew_set-group').find('.add-row')
                    var content_gallery_third = $('#contentgallerythirdbanked_set-group, #contentgallerythirdnobanked_set-group, #contentgallerythirdbankingreports_set-group, #contentgallerythirdservices_set-group, #contentgallerythirdnew_set-group').find('.add-row')
                    var content_title_text_fourth = $('#contenttitletextfourthbanked_set-group, #contenttitletextfourthnobanked_set-group, #contenttitletextfourthbankingreports_set-group, #contenttitletextfourthservices_set-group, #contenttitletextfourthnew_set-group').find('.add-row')
                    var content_text_fourth = $('#contenttextfourthbanked_set-group, #contenttextfourthnobanked_set-group, #contenttextfourthbankingreports_set-group, #contenttextfourthservices_set-group, #contenttextfourthnew_set-group').find('.add-row')
                    var content_gallery_fourth = $('#contentgalleryfourthbanked_set-group, #contentgalleryfourthnobanked_set-group, #contentgalleryfourthbankingreports_set-group, #contentgalleryfourthservices_set-group, #contentgalleryfourthnew_set-group').find('.add-row')
                    var content_text_fifth = $('#contenttextfifthbanked_set-group, #contenttextfifthnobanked_set-group, #contenttextfifthbankingreports_set-group, #contenttextfifthservices_set-group, #contenttextfifthnew_set-group').find('.add-row')
                    var content_text_seventh = $('#contenttextseventhbanked_set-group, #contenttextseventhnobanked_set-group, #contenttextseventhbankingreports_set-group, #contenttextseventhservices_set-group, #contenttextseventhnew_set-group').find('.add-row')
                    var content_text_third = $('#contenttextthirdbanked_set-group, #contenttextthirdnobanked_set-group, #contenttextthirdbankingreports_set-group, #contenttextthirdservices_set-group, #contenttextthirdnew_set-group').find('.add-row')

                    // Fix
                    if (content_text_third.length > 0) {
                        content_text_third.children()[0].click()
                    }

                    if (content_gallery_first.length > 0) {
                        content_gallery_first.children()[0].click()
                    }

                    if (content_text_second.length > 0) {
                        content_text_second.children()[0].click()
                    }

                    if (content_gallery_second.length > 0) {
                        content_gallery_second.children()[0].click()
                    }

                    if (content_image_text.length > 0) {
                        content_image_text.children()[0].click()
                    }

                    if (content_gallery_third.length > 0) {
                        content_gallery_third.children()[0].click()
                    }

                    if (content_text_fourth.length > 0) {
                        content_text_fourth.children()[0].click()
                    }

                    if (content_title_text_fourth.length > 0) {
                        content_title_text_fourth.children()[0].click()
                    }

                    if (content_gallery_fourth.length > 0) {
                        content_gallery_fourth.children()[0].click()
                    }

                    if (content_text_fifth.length > 0) {
                        content_text_fifth.children()[0].click()
                    }

                    if (content_text_seventh.length > 0) {
                        content_text_seventh.children()[0].click()
                    }

                    var object_to_add = $('#contentgalleryfifthbanked_set-group, #contentgalleryfifthnobanked_set-group, #contentgalleryfifthbankingreports_set-group, #contentgalleryfifthservices_set-group, #contentgalleryfifthnew_set-group').find('.add-row')
                    // object_to_add.children().find('.add-row').children()[0].click()
                    // object_to_add.children().find('.add-row').children()[0].click()

                    if (object_to_add.length > 0) {
                        try {
                            object_to_add.children()[0].click()
                            object_to_add.children()[0].click()
                        } catch (e) {
                        }
                    }

                    object_to_add = $('#contenttextsixthbanked_set-group, #contenttextsixthnobanked_set-group, #contenttextsixthbankingreports_set-group,  #contenttextsixthservices_set-group,  #contenttextsixthnew_set-group').find('.add-row')

                    if (object_to_add.length > 0) {
                        try {
                            object_to_add.children()[0].click()
                            object_to_add.children()[0].click()
                        } catch (e) {
                        }
                    }
                }
            }, 1000, second);
    } else if (template === '7') {
        $('#contenttextfirstbanked_set-group, #contenttextfirstnobanked_set-group, #contenttextfirstbankingreports_set-group, #contenttextfirstservices_set-group, #contenttextfirstnew_set-group').fadeIn();
        $('#contentgalleryfirstbanked_set-group, #contentgalleryfirstnobanked_set-group,  #contentgalleryfirstbankingreports_set-group, #contentgalleryfirstservices_set-group, #contentgalleryfirstnew_set-group').fadeIn();
        $('#contenttextimagefirstbanked_set-group, #contenttextimagefirstnobanked_set-group, #contenttextimagefirstbankingreports_set-group, #contenttextimagefirstservices_set-group, #contenttextimagefirstnew_set-group').fadeOut();
        $('#contenttextsecondbanked_set-group, #contenttextsecondnobanked_set-group, #contenttextsecondbankingreports_set-group, #contenttextsecondservices_set-group, #contenttextsecondnew_set-group').fadeIn();
        $('#contentgallerysecondbanked_set-group, #contentgallerysecondnobanked_set-group, #contentgallerysecondbankingreports_set-group, #contentgallerysecondservices_set-group, #contentgallerysecondnew_set-group').fadeIn();
        $('#contentimagetextbanked_set-group, #contentimagetextnobanked_set-group, #contentimagetextbankingreports_set-group, #contentimagetextservices_set-group, #contentimagetextnew_set-group').fadeOut();
        $('#contenttextimagesecondbanked_set-group, #contenttextimagesecondnobanked_set-group, #contenttextimagesecondbankingreports_set-group, #contenttextimagesecondservices_set-group, #contenttextimagesecondnew_set-group').fadeOut();
        $('#contenttextthirdbanked_set-group, #contenttextthirdnobanked_set-group, #contenttextthirdbankingreports_set-group, #contenttextthirdservices_set-group, #contenttextthirdnew_set-group').fadeOut();
        $('#contentgallerythirdbanked_set-group, #contentgallerythirdnobanked_set-group, #contentgallerythirdbankingreports_set-group, #contentgallerythirdservices_set-group, #contentgallerythirdnew_set-group').fadeOut();
        $('#contenttitletextfourthbanked_set-group, #contenttitletextfourthnobanked_set-group, #contenttitletextfourthbankingreports_set-group, #contenttitletextfourthservices_set-group, #contenttitletextfourthnew_set-group').fadeOut();
        $('#contenttextfourthbanked_set-group, #contenttextfourthnobanked_set-group, #contenttextfourthbankingreports_set-group, #contenttextfourthservices_set-group, #contenttextfourthnew_set-group').fadeIn();
        $('#contentgalleryfourthbanked_set-group, #contentgalleryfourthnobanked_set-group, #contentgalleryfourthbankingreports_set-group, #contentgalleryfourthservices_set-group, #contentgalleryfourthnew_set-group').fadeOut();
        $('#contenttextfifthbanked_set-group, #contenttextfifthnobanked_set-group, #contenttextfifthbankingreports_set-group, #contenttextfifthservices_set-group, #contenttextfifthnew_set-group').fadeOut();
        $('#contentgalleryfifthbanked_set-group, #contentgalleryfifthnobanked_set-group, #contentgalleryfifthbankingreports_set-group, #contentgalleryfifthservices_set-group, #contentgalleryfifthnew_set-group').fadeOut();
        $('#contenttextsixthbanked_set-group, #contenttextsixthnobanked_set-group, #contenttextsixthbankingreports_set-group,  #contenttextsixthservices_set-group,  #contenttextsixthnew_set-group').fadeOut();
        $('#contenttextseventhbanked_set-group, #contenttextseventhnobanked_set-group, #contenttextseventhbankingreports_set-group, #contenttextseventhservices_set-group, #contenttextseventhnew_set-group').fadeOut();

        // activate extra row
        setTimeout(
            function () {
                if (second === true) {
                    // Show Carrousel New
                    var content_media_first_new = $('#contentmediafirstnew_set-group')
                    if (content_media_first_new.length > 0) {
                        content_media_first_new.fadeIn();
                        django.jQuery('.ui-sortable thead').first().show();
                        content_media_first_new.find('a').parent().parent().show();
                    }

                    var content_text_first = $('#contenttextfirstbanked_set-group, #contenttextfirstnobanked_set-group, #contenttextfirstbankingreports_set-group, #contenttextfirstservices_set-group, #contenttextfirstnew_set-group').find('.add-row')
                    var content_gallery_first = $('#contentgalleryfirstbanked_set-group, #contentgalleryfirstnobanked_set-group,  #contentgalleryfirstbankingreports_set-group, #contentgalleryfirstservices_set-group, #contentgalleryfirstnew_set-group').find('.add-row')
                    var content_text_second = $('#contenttextsecondbanked_set-group, #contenttextsecondnobanked_set-group, #contenttextsecondbankingreports_set-group, #contenttextsecondservices_set-group, #contenttextsecondnew_set-group').find('.add-row')
                    var content_gallery_second = $('#contentgallerysecondbanked_set-group, #contentgallerysecondnobanked_set-group, #contentgallerysecondbankingreports_set-group, #contentgallerysecondservices_set-group, #contentgallerysecondnew_set-group').find('.add-row')
                    var content_text_fourth = $('#contenttextfourthbanked_set-group, #contenttextfourthnobanked_set-group, #contenttextfourthbankingreports_set-group, #contenttextfourthservices_set-group, #contenttextfourthnew_set-group').find('.add-row')

                    if (content_text_first.length > 0) {
                        content_text_first.children()[0].click()
                    }

                    if (content_gallery_first.length > 0) {
                        content_gallery_first.children()[0].click()
                    }

                    if (content_text_second.length > 0) {
                        content_text_second.children()[0].click()
                    }

                    if (content_gallery_second.length > 0) {
                        content_gallery_second.children()[0].click()
                    }

                    if (content_text_fourth.length > 0) {
                        content_text_fourth.children()[0].click()
                    }

                }

            }, 1000, second);

    } else if (template === '8') {
        $('#contenttextfirstbanked_set-group, #contenttextfirstnobanked_set-group, #contenttextfirstbankingreports_set-group, #contenttextfirstservices_set-group, #contenttextfirstnew_set-group').fadeIn();
        $('#contentgalleryfirstbanked_set-group, #contentgalleryfirstnobanked_set-group,  #contentgalleryfirstbankingreports_set-group, #contentgalleryfirstservices_set-group, #contentgalleryfirstnew_set-group').fadeIn();
        $('#contenttextimagefirstbanked_set-group, #contenttextimagefirstnobanked_set-group, #contenttextimagefirstbankingreports_set-group, #contenttextimagefirstservices_set-group, #contenttextimagefirstnew_set-group').fadeOut();
        $('#contenttextsecondbanked_set-group, #contenttextsecondnobanked_set-group, #contenttextsecondbankingreports_set-group, #contenttextsecondservices_set-group, #contenttextsecondnew_set-group').fadeIn();
        $('#contentgallerysecondbanked_set-group, #contentgallerysecondnobanked_set-group, #contentgallerysecondbankingreports_set-group, #contentgallerysecondservices_set-group, #contentgallerysecondnew_set-group').fadeIn();
        $('#contentimagetextbanked_set-group, #contentimagetextnobanked_set-group, #contentimagetextbankingreports_set-group, #contentimagetextservices_set-group, #contentimagetextnew_set-group').fadeOut();
        $('#contenttextimagesecondbanked_set-group, #contenttextimagesecondnobanked_set-group, #contenttextimagesecondbankingreports_set-group, #contenttextimagesecondservices_set-group, #contenttextimagesecondnew_set-group').fadeOut();
        $('#contenttextthirdbanked_set-group, #contenttextthirdnobanked_set-group, #contenttextthirdbankingreports_set-group, #contenttextthirdservices_set-group, #contenttextthirdnew_set-group').fadeIn();
        $('#contentgallerythirdbanked_set-group, #contentgallerythirdnobanked_set-group, #contentgallerythirdbankingreports_set-group, #contentgallerythirdservices_set-group, #contentgallerythirdnew_set-group').fadeOut();
        $('#contenttitletextfourthbanked_set-group, #contenttitletextfourthnobanked_set-group, #contenttitletextfourthbankingreports_set-group, #contenttitletextfourthservices_set-group, #contenttitletextfourthnew_set-group').fadeOut();
        $('#contenttextfourthbanked_set-group, #contenttextfourthnobanked_set-group, #contenttextfourthbankingreports_set-group, #contenttextfourthservices_set-group, #contenttextfourthnew_set-group').fadeOut();
        $('#contentgalleryfourthbanked_set-group, #contentgalleryfourthnobanked_set-group, #contentgalleryfourthbankingreports_set-group, #contentgalleryfourthservices_set-group, #contentgalleryfourthnew_set-group').fadeOut();
        $('#contenttextfifthbanked_set-group, #contenttextfifthnobanked_set-group, #contenttextfifthbankingreports_set-group, #contenttextfifthservices_set-group, #contenttextfifthnew_set-group').fadeOut();
        $('#contentgalleryfifthbanked_set-group, #contentgalleryfifthnobanked_set-group, #contentgalleryfifthbankingreports_set-group, #contentgalleryfifthservices_set-group, #contentgalleryfifthnew_set-group').fadeOut();
        $('#contenttextsixthbanked_set-group, #contenttextsixthnobanked_set-group, #contenttextsixthbankingreports_set-group,  #contenttextsixthservices_set-group,  #contenttextsixthnew_set-group').fadeOut();
        $('#contenttextseventhbanked_set-group, #contenttextseventhnobanked_set-group, #contenttextseventhbankingreports_set-group, #contenttextseventhservices_set-group, #contenttextseventhnew_set-group').fadeOut();

        // activate extra row
        setTimeout(
            function () {
                if (second === true) {
                    // Hide Carrousel New
                    var content_media_first_new = $('#contentmediafirstnew_set-group')
                    if (content_media_first_new.length > 0) {
                        content_media_first_new.fadeOut();
                        django.jQuery('.ui-sortable thead').first().hide();
                    }

                    // $('#contenttextfirstbanked_set-group, #contenttextfirstnobanked_set-group, #contenttextfirstbankingreports_set-group, #contenttextfirstservices_set-group, #contenttextfirstnew_set-group').find('.add-row').children()[0].click()
                    // $('#contentgalleryfirstbanked_set-group, #contentgalleryfirstnobanked_set-group,  #contentgalleryfirstbankingreports_set-group, #contentgalleryfirstservices_set-group, #contentgalleryfirstnew_set-group').find('.add-row').children()[0].click()
                    var content_gallery_second = $('#contentgallerysecondbanked_set-group, #contentgallerysecondnobanked_set-group, #contentgallerysecondbankingreports_set-group, #contentgallerysecondservices_set-group, #contentgallerysecondnew_set-group').find('.add-row')

                    if (content_gallery_second.length > 0) {
                        // if (content_gallery_second.eq(0).prev().prev().find('select').val() === 'IMAGE') {
                        content_gallery_second.children()[0].click()
                        //}
                    }

                    var content_text_first = $('#contenttextfirstbanked_set-group, #contenttextfirstnobanked_set-group, #contenttextfirstbankingreports_set-group, #contenttextfirstservices_set-group, #contenttextfirstnew_set-group').find('.add-row')
                    if (content_text_first.length > 0) {
                        content_text_first.children()[0].click()
                    }

                    var content_gallery_first = $('#contentgalleryfirstbanked_set-group, #contentgalleryfirstnobanked_set-group,  #contentgalleryfirstbankingreports_set-group, #contentgalleryfirstservices_set-group, #contentgalleryfirstnew_set-group').find('.add-row')
                    if (content_gallery_first.length > 0) {
                        // if (content_gallery_first.eq(0).prev().prev().find('select').val() === 'IMAGE') {
                        content_gallery_first.children()[0].click()
                        // }
                    }

                    var object_to_add = $('#contenttextthirdbanked_set-group, #contenttextthirdnobanked_set-group, #contenttextthirdbankingreports_set-group, #contenttextthirdservices_set-group, #contenttextthirdnew_set-group').find('.add-row')
                    if (object_to_add.length > 0) {
                        try {
                            object_to_add.children()[0].click()
                        } catch (e) {
                        }
                    }

                    var object_to_add = $('#contenttextsecondbanked_set-group, #contenttextsecondnobanked_set-group, #contenttextsecondbankingreports_set-group, #contenttextsecondservices_set-group, #contenttextsecondnew_set-group').find('.add-row')
                    if (object_to_add.length > 0) {
                        try {
                            object_to_add.children()[0].click()
                            object_to_add.children()[0].click()
                        } catch (e) {
                        }
                    }
                }

            }, 1000, second);

    }

    Utils.prototype.CloseAllInline();
    Utils.prototype.DeleteOldRegister(second);
    Utils.prototype.HideAddRow();
    Utils.prototype.ShowAddElementsTemplates(false);
    Utils.prototype.HideTitleTemplate(template);
}

Utils.prototype.DeleteOldContent = function () {

    setTimeout(
        function () {
            $('.field-image_desktop input').val('')
            $('.field-image_mobile input').val('')

            var ckeditor = django.jQuery('.field-text .cke_chrome')
            var i;
            for (i = 0; i < ckeditor.length; i++) {
                ckeditor.eq(i).prev().val(
                    ckeditor.eq(i).find('div').eq(1).find('iframe').contents().find("body").html('')
                )
            }

        }, 1000);
}

Utils.prototype.HideTitleTemplate = function (template) {

    setTimeout(
        function () {
            if (template === '2') {
                django.jQuery('#id_contenttextsecondservices_set-0-title').val('-');
                django.jQuery('#id_contenttextsecondservices_set-0-title').parent().hide();
            } else {
                django.jQuery('#id_contenttextsecondservices_set-0-title').parent().hide();
            }

        }, 1000);


}

Utils.prototype.LoadSelectorTemplateOnLoad = function () {
    var template = $('#id_template').val()
    $('#template-' + template).parent().css('box-shadow', '0 5px 10px rgb(46 247 192 / 80%)')
}

Utils.prototype.DisableField = function () {
    setTimeout(
        function () {
            var list_type_value = $('.inline-group .field-type select');
            var list_url = $('.inline-group .field-url');
            var list_file = $('.inline-group .field-file');
            var list_image_desktop = $('.inline-group .field-image_desktop');
            var list_image_mobile = $('.inline-group .field-image_mobile');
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
        }, 800);

}

Utils.prototype.ActivateTypeResource = function () {

    setTimeout(
        function () {
            $('.aligned').eq(0).find('.field-type select').trigger('change');
        }, 500);

}

Utils.prototype.ActivatePointerEventOnLoad = function () {
    let first_gallery = $('#contentgalleryfirstbanked_set-group, #contentgalleryfirstnobanked_set-group,  #contentgalleryfirstbankingreports_set-group, #contentgalleryfirstservices_set-group, #contentgalleryfirstnew_set-group').find('.has_original')
    if (first_gallery.length > 1) {
        first_gallery.find('select').css('pointer-events', 'none');
    }
}
Utils.prototype.initialize = function () {

    const self = this;
    self.handler();
    self.AutoCompleteOff();

    var getUrl = window.location;
    if (String(getUrl.pathname).includes('add')) {
        self.ChooseTemplate(true);
    } else if (String(getUrl.pathname).includes('change')) {
        self.ChooseTemplate(false);
    }

    self.LoadSelectorTemplateOnLoad();
    self.ReplaceErrorText();
    self.ShowRelatedNews();
    self.DisableField();
    self.ActivateTypeResource();
    self.ActivatePointerEventOnLoad();
};

Utils.prototype.ShowRelatedNews = function () {
    let template = $('.field-template select').val();
    if (template === '3' || template === '4') {
        $('.field-related_content').show();
    } else {
        $('.field-related_content').hide();
        $('#id_related_content').prop('checked', false);
    }
}

Utils.prototype.CarouselDisableFields = function (formsetName, event, row) {

    setTimeout(function () {

        var gallery_first = $('#contentgalleryfirstbanked_set-group, #contentgalleryfirstnobanked_set-group,  #contentgalleryfirstbankingreports_set-group, #contentgalleryfirstservices_set-group, #contentgalleryfirstnew_set-group');
        // var gallery_second = $('#contentgallerysecondbanked_set-group, #contentgallerysecondnobanked_set-group, #contentgallerysecondbankingreports_set-group, #contentgallerysecondservices_set-group, #contentgallerysecondnew_set-group');

        if (formsetName === 'contentgalleryfirstbanked_set' || formsetName === 'contentgalleryfirstnobanked_set' || formsetName === 'contentgalleryfirstbankingreports_set' || formsetName === 'contentgalleryfirstservices_set' || formsetName === 'contentgalleryfirstnew_set') {

            if (event === 'ADD' && gallery_first.find('select').length > 2) {
                row.find('select').val('IMAGE');
                row.find('input').eq(0).val('')

                row.find('select').trigger('change');
                row.find('select').css('pointer-events', 'none');

                row.prev().find('select').val('IMAGE');
                row.prev().find('input').eq(0).val('')

                // row.prev().find('select').trigger('change');
                row.prev().find('select').css('pointer-events', 'none');

            } else if (event === 'REMOVE' && gallery_first.find('select').length <= 2) {
                gallery_first.find('select').css('pointer-events', '');
            }

        }

        // if (formsetName === 'contentgallerysecondbanked_set' || formsetName === 'contentgallerysecondnobanked_set' || formsetName === 'contentgallerysecondbankingreports_set' || formsetName === 'contentgallerysecondservices_set' || formsetName === 'contentgallerysecondnew_set') {
        //     if (event === 'ADD' && gallery_second.find('select').length > 2) {
        //         row.find('select').val('IMAGE');
        //         row.find('input').val('');
        //         row.find('select').trigger('change');
        //         row.find('select').css('pointer-events', 'none');
        //
        //         row.prev().find('select').val('IMAGE');
        //         row.prev().find('input').val('');
        //
        //         //No lanza el triger revisar
        //         // row.prev().find('select').trigger('change');
        //         row.prev().find('select').css('pointer-events', 'none');
        //
        //     } else if (event === 'REMOVE' && gallery_second.find('select').length <= 2) {
        //         gallery_second.find('select').css('pointer-events', '');
        //     }
        // }

        Utils.prototype.DisableField();
    }, 1000);

}

Utils.prototype.ShowAddElementsTemplates = function (selector) {
    let template = $('#id_template').val();
    if (template === '8') {
        setTimeout(
            function () {
                var gallery_first = $('#contentgalleryfirstbanked_set-group, #contentgalleryfirstnobanked_set-group,  #contentgalleryfirstbankingreports_set-group, #contentgalleryfirstservices_set-group, #contentgalleryfirstnew_set-group');
                // var gallery_second = $('#contentgallerysecondbanked_set-group, #contentgallerysecondnobanked_set-group, #contentgallerysecondbankingreports_set-group, #contentgallerysecondservices_set-group, #contentgallerysecondnew_set-group');
                gallery_first.find('.add-row').show();
                //gallery_second.find('.add-row').show();
                if (selector === true) {
                    gallery_first.find('select').val('IMAGE');
                    gallery_first.find('select').trigger('change');
                    // gallery_second.find('select').val('IMAGE');
                    // gallery_second.find('select').trigger('change');
                }
            }, 1200);
    }
}

Utils.prototype.handler = function () {
    var firstTime = localStorage.getItem("first_time")

    django.jQuery(document).on('formset:added', function (event, $row, formsetName) {
        Utils.prototype.CarouselDisableFields(formsetName, 'ADD', $row)
    });

    django.jQuery(document).on('formset:removed', function (event, $row, formsetName) {
        Utils.prototype.CarouselDisableFields(formsetName, 'REMOVE', $row)
    });

    $('body').on('change', '.field-template select', function () {
        Utils.prototype.ChooseTemplate(true);
        Utils.prototype.ShowRelatedNews();
        Utils.prototype.ShowAddElementsTemplates(true);
        Utils.prototype.DeleteOldContent();
    })

};

$(function () {
    new Utils();
});
