const OurAssociation = function () {
    this.initialize();
};

OurAssociation.prototype.HideElements = function () {


    $(document).ready(function () {
        $('.submit-row').children().eq(2).hide();
        $('.submit-row').children().eq(1).hide();
    });
}

OurAssociation.prototype.ReplaceErrorText = function () {
    var text = $('.field-file .errorlist').text();
    text = text.replace('File type ', 'Archivo de Tipo ').replace(' is not allowed. Allowed types are: ', ' no esta permitido. El archivo permitido es de tipo ')
    $('.field-file .errorlist').text(text);
}

OurAssociation.prototype.initialize = function () {

    const self = this;
    self.handler();
    self.HideElements();
    self.ReplaceErrorText();
};

OurAssociation.prototype.handler = function () {
    django.jQuery('.field-year input').keypress(function (e) {
        if (e.which !== 8 && e.which !== 0 && (e.which < 48 || e.which > 57)) {
            return false;
        }
    })
};

$(function () {
    new OurAssociation();
});
