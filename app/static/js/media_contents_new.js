const News = function () {
    this.initialize();
    django.jQuery('.module h2').first().show();
};

News.prototype.initialize = function () {

    const self = this;
    self.handler();
    // self.HideFields();
};

News.prototype.HideFields = function (){
    $('.field-pastday').hide()
}

News.prototype.AddStyleField = function (){
    $('.vLargeTextField').css()
}

News.prototype.handler = function () {

    // django.jQuery('.field-updated_date input').on('change focus', function () {
    //     var actual_date = django.jQuery("#id_updated_date").val();
    //     var pastday = django.jQuery('#id_pastday').val();
    //
    //     if (actual_date < pastday) {
    //         Swal.fire({
    //             icon: 'error',
    //             title: 'Oops...',
    //             text: 'La fecha de actualización no puede ser menor a la fecha actual!',
    //         })
    //         django.jQuery("#id_updated_date").val(pastday);
    //         return false
    //     }
    // });

};

$(function () {
    new News();
});

