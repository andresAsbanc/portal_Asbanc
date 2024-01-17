const OtherPages = function () {
    this.initialize();

};

OtherPages.prototype.showAdd = function () {
    $('.add-row').show();
}

OtherPages.prototype.HideElements = function () {
    $(document).ready(function () {
        $('.submit-row').children().eq(2).hide();
        $('.submit-row').children().eq(1).hide();
        $('.field-tagging').hide();
        $('.field-tagging_first').hide();
    });
}

OtherPages.prototype.TagInput = function () {
    var tagging_input = $('#id_tagging_input')

    if (tagging_input.length > 0) {
        tagging_input.tagsInput();
    }

    var tagging_first_input = $('#id_tagging_first_input')

    if (tagging_first_input.length > 0) {
        tagging_first_input.tagsInput();
    }
}

OtherPages.prototype.LoadValuesTagsInput = function () {

    var tagging = $('#id_tagging_input')
    if (tagging.length > 0) {
        tagging.importTags(tagging.parent().parent().prev().children().find('input').val())
    }

    var tagging_first = $('#id_tagging_first_input')
    if (tagging_first.length > 0) {
        tagging_first.importTags(tagging_first.parent().parent().prev().children().find('input').val())
    }
}

OtherPages.prototype.AssignDataTagInput = function (value) {
    value.parent().parent().prev().children().find('input').val(value.val())
}

OtherPages.prototype.initialize = function () {

    const self = this;
    self.handler();
    self.showAdd();
    self.TagInput();
    self.LoadValuesTagsInput();
    self.HideElements();
};

OtherPages.prototype.handler = function () {
    django.jQuery('#otherpages_form').on('submit', function (e) {
        var tagging = $('#id_tagging_input')
        if (tagging.val() === '') {
            Swal.fire({
                icon: 'error',
                title: 'Oops...',
                text: 'El campo "Grupos" no debe estar vacío',
            })
            e.preventDefault();
            return false
        } else {
            OtherPages.prototype.AssignDataTagInput(tagging);
        }

        tagging = $('#id_tagging_first_input')
        if (tagging.val() === '') {
            Swal.fire({
                icon: 'error',
                title: 'Oops...',
                text: 'El campo "Categorias" no debe estar vacío',
            })
            e.preventDefault();
            return false
        } else {
            OtherPages.prototype.AssignDataTagInput(tagging);
        }

    })
};

$(function () {
    new OtherPages();
});
