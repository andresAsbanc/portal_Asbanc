const Event = function () {
    this.initialize();
};


Event.prototype.ActivateHTML = function () {

    setTimeout(
        function () {
            var ckeditor = django.jQuery('.field-text .cke_chrome')
            for (var i = 0; i < ckeditor.length; i++) {
                let element = ckeditor.eq(i).find('div').eq(1).find('iframe').contents()
                    element.find('body').attr('class', "cke_editable cke_editable_themed cke_contents_ltr cke_show_borders")
                    element.find('body').attr('contenteditable', 'true')
                    element.find('body').attr('spellcheck', 'false')
            }

        }, 500);

}

Event.prototype.initialize = function () {

    const self = this;
    self.handler();
};

Event.prototype.handler = function () {
    django.jQuery('.submit-row input').on('click', function (e) {
        var ckeditor = django.jQuery('.field-text .cke_chrome')
        var i;
        for (i = 0; i < ckeditor.length; i++) {
            ckeditor.eq(i).prev().val(
                ckeditor.eq(i).find('div').eq(1).find('iframe').contents().find("body").html()
            )
        }

    });

    django.jQuery(document).on('formset:added', function (event, $row, formsetName) {
        Event.prototype.ActivateHTML();
    });

};

$(function () {
    new Event();
});

