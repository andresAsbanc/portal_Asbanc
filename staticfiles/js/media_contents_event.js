const Events = function () {
    this.initialize();
    django.jQuery('.module h2').first().show();
};

Events.prototype.initialize = function () {

    const self = this;
    self.handler();
    self.showAdd();
    self.HideAdd();
    self.AddText();
};

Events.prototype.AddText = function () {
    $('.djn-drag-handler').css('padding-left', '30px');
}

Events.prototype.showAdd = function () {
    $('.add-row').show();
}

Events.prototype.HideAdd = function () {
    $('.field-my_order input').css('display', 'none')
    $('.field-my_order').append('↑ ↓')
}

Events.prototype.handler = function () {

};

$(function () {
    new Events();
});

