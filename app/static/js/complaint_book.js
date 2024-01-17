const ComplaintBook = function () {
    this.initialize();

};


ComplaintBook.prototype.AddAttrTarget = function () {
    var getUrl = window.location;
    if (String(getUrl.pathname).includes('change')) {
        $('.field-file a').attr('target', '_blank');
    }
}


ComplaintBook.prototype.initialize = function () {

    const self = this;
    self.handler();
    self.AddAttrTarget();
};


ComplaintBook.prototype.handler = function () {
}


$(function () {
    new ComplaintBook();
});
