const Users = function () {
    this.initialize();
};

Users.prototype.HideFields = function () {
    var getUrl = window.location;
    if (String(getUrl.pathname).includes('change')) {
        $('.field-user_permissions').hide();
        $('.field-is_superuser').hide();
        $('.field-name').hide();
        $('.aligned').last().hide();
        $('.object-tools li').last();
    }
}

Users.prototype.initialize = function () {

    const self = this;
    self.handler();
    self.HideFields();
};

Users.prototype.handler = function () {
};

$(function () {
    new Users();
});

