const Tips = function () {
    this.initialize();
    django.jQuery('.module h2').first().show();
};

Tips.prototype.initialize = function () {

    const self = this;
    self.handler();
};

Tips.prototype.handler = function () {

};

$(function () {
    new Tips();
});

