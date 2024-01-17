const Homes = function () {
    this.initialize();

};

Homes.prototype.PreLoadSelectors = function () {
    var type_obj_one = $('.field-type_one select');
    var type_obj_two = $('.field-type_two select');

    var selector_box_one = type_obj_one.parent().parent().next().find('select')
    var selector_box_two = type_obj_two.parent().parent().next().find('select')

    if (selector_box_one.val() === '') {
        Homes.prototype.SelectorLoader(type_obj_one.val(), selector_box_one.attr('id'));
    }

    if (selector_box_one.val() === '') {
        Homes.prototype.SelectorLoader(type_obj_two.val(), selector_box_two.attr('id'));
    }
}

Homes.prototype.HideElements = function () {
    $(document).ready(function () {
        $('.submit-row').children().eq(2).hide();
        $('.submit-row').children().eq(1).hide();
    });
}

Homes.prototype.initialize = function () {

    const self = this;
    self.handler();
    self.PreLoadSelectors();
    self.HideElements();
};


Homes.prototype.SelectorLoader = function (type_obj, selector_box) {
    var type_str = 'events'
    if (type_obj !== 'EVENT') {
        type_str = 'webinars'
    }
    var getUrl = window.location;
    var url = getUrl.protocol + "//" + getUrl.host + "/api/" + type_str + "/"

    var promise = Utils.prototype.ajax(
        url,
        undefined,
        "GET",
        ""
    );
    promise.done(function (obj) {
        $('#' + selector_box).empty();
        if (obj.length > 0) {
            obj.forEach((e) => {
                const zeroPad = (num, places) => String(num).padStart(places, '0')
                $('#' + selector_box).append($('<option>', {
                    value: e.id,
                    text: zeroPad(e.id, 4) + ' ' + e.title
                }));

            });
        }

    });
}

Homes.prototype.handler = function () {
django.jQuery('.field-text .cke_chrome')
    django.jQuery('.field-type_one select').on('change', function () {
        var type_obj = this.value
        var selector_box = $('#' + this.id).parent().parent().next().find('select').attr('id');
        Homes.prototype.SelectorLoader(type_obj, selector_box);
    });

    django.jQuery('.field-type_two select').on('change', function () {
        var type_obj = this.value
        var selector_box = $('#' + this.id).parent().parent().next().find('select').attr('id');
        Homes.prototype.SelectorLoader(type_obj, selector_box);
    });

};

$(function () {
    new Homes();
});

