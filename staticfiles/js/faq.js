const Faq = function () {
    this.initialize();

};


Faq.prototype.HideElements = function () {
    $(document).ready(function () {
        $('.submit-row').children().eq(2).hide();
        $('.submit-row').children().eq(1).hide();
    })
}


Faq.prototype.initialize = function () {

    const self = this;
    self.handler();
    self.HideElements();
};


Faq.prototype.handler = function () {
}


$(function () {
    new Faq();
});
