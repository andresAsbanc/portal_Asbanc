const Policy = function () {
    this.initialize();

};


Policy.prototype.HideElements = function () {
    $(document).ready(function () {
        $('.submit-row').children().eq(2).hide();
        $('.submit-row').children().eq(1).hide();
    })
}


Policy.prototype.initialize = function () {

    const self = this;
    self.handler();
    self.HideElements();
};


Policy.prototype.handler = function () {
}


$(function () {
    new Policy();
});
