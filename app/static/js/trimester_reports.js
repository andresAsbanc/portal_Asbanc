const Trimesters = function () {
    this.initialize();
    django.jQuery('.module h2').first().show();

};

Trimesters.prototype.HideElements = function () {
    $(document).ready(function () {
        $('.submit-row').children().eq(2).hide();
        $('.submit-row').children().eq(1).hide();
    });
}

Trimesters.prototype.initialize = function () {

    const self = this;
    self.handler();
    self.HideElements();
};

Trimesters.prototype.handler = function () {

    django.jQuery('.field-year input').keypress(function (e) {
        if (e.which !== 8 && e.which !== 0 && (e.which < 48 || e.which > 57)) {
            return false;
        }
    })

};

$(function () {
    new Trimesters();
});

