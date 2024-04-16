<template>
    <b-modal id="modal-comentarios" hide-header hide-footer>
        <div class="line-close" @click="$bvModal.hide('modal-comentarios')"></div>
        <h1 class="title">comentarios</h1>
        <ul class="list-comments">
            <li>
                <h6>Yasmine Andía - <span>Hace 7 meses</span></h6>
                <b-row class="mb-3">
                    <b-col cols="10">
                        <p>Lorem Ipsum is simply dummy text of the printing and typesetting industry.</p>
                        <b-link class="reply">Responder</b-link>
                    </b-col>
                    <b-col  cols="2" class="pl-0">
                        <a class="like"><b-icon icon="heart" />16</a>
                    </b-col>
                </b-row>
                <ul>
                    <li>
                        <h6>Yasmine Andía - <span>Hace 7meses</span></h6>
                        <b-row class="mb-3">
                            <b-col cols="10">
                                <p>Lorem Ipsum is simply dummy text of the printing and typesetting industry.</p>
                                <b-link class="reply">Responder</b-link>
                            </b-col>
                            <b-col cols="2" class="pl-0">
                                <a class="like"><b-icon icon="heart-fill" />16</a>
                            </b-col>
                        </b-row>
                    </li>
                    <li>
                        <h6>Yasmine Andía - <span>Hace 7meses</span></h6>
                        <b-row class="mb-3">
                            <b-col cols="10">
                                <p>Lorem Ipsum is simply dummy text of the printing and typesetting industry.</p>
                                <b-link class="reply">Responder</b-link>
                            </b-col>
                            <b-col cols="2" class="pl-0">
                                <a class="like"><b-icon icon="heart" /></a>
                            </b-col>
                        </b-row>
                    </li>
                </ul>
            </li>
        </ul>
        <b-form-textarea
        placeholder="Publica tu comentario"
        no-resize
        ></b-form-textarea>
    </b-modal>
</template>