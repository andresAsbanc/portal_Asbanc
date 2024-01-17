const BankingReports = function () {
    this.initialize();
    django.jQuery('.module h2').first().show();

    setTimeout(
        function () {
            django.jQuery('.ui-sortable thead').first().hide();
        }, 1000);

};

BankingReports.prototype.HideElements = function () {

    $(document).ready(function () {
        $('.submit-row').children().eq(2).hide();
        $('.submit-row').children().eq(1).hide();
    });
    $('.field-actualday').hide();
}

BankingReports.prototype.ReplaceErrorText = function () {
    var text = $('.field-file .errorlist').text();
    text = text.replace('File type ', 'Archivo de Tipo ').replace(' is not allowed. Allowed types are: ', ' no esta permitido. El archivo permitido es de tipo ')
    $('.field-file .errorlist').text(text);
}

BankingReports.prototype.initialize = function () {
    const self = this;
    self.handler();
    self.ReplaceErrorText();
    self.HideElements();
};

BankingReports.prototype.handler = function () {

    $('body').on('click', '.add-row a', function () {
        django.jQuery('.ui-sortable thead').first().show();
    })

    $('body').on('change focus', '.field-register_date input', function (e) {
        var modified_date = this.value
        var actual_date = django.jQuery('#id_actualday').val();

        if (Utils.prototype.ConverStringToDate(actual_date) < Utils.prototype.ConverStringToDate(modified_date)) {
            Swal.fire({
                icon: 'error',
                title: 'Oops...',
                text: 'La fecha no puede ser mayor a la fecha actual!',
            })
            django.jQuery('#' + this.id).val(actual_date);
            return false
        }
    })

};

$(function () {
    new BankingReports();
});

