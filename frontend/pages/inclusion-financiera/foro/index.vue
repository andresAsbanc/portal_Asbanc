<template>
    <div>
        <div class="bg-blue-gradient">
            <div class="container">
                <UsersMenu />
                <h1 class="title-xl text-center no-border">Busca un tema</h1>
                <div class="m-auto foro-filtros" style="max-width: 49rem;">
                    <b-row>
                        <b-col md="4">
                            <b-form-group label="Categoría">
                                <b-form-select class="input-rounded" v-model="filterCategory">
                                    <template #first>
                                        <b-form-select-option :value="null" >-Selecciona-</b-form-select-option>
                                    </template>
                                    <b-form-select-option v-for="(category,index) in postCategories" :key="index" :value="category.id">{{category.title}}</b-form-select-option>
                                </b-form-select>
                            </b-form-group>
                        </b-col>
                        <b-col md="4">
                            <b-form-group label="Criterio de búsqueda">
                                <b-form-input class="input-rounded" size="lg" placeholder="Busca aquí" v-model="filterTerm">
                                </b-form-input>
                            </b-form-group>
                        </b-col>
                        <b-col md="4" class="align-self-end">
                            <b-form-group>
                                <a @click="getPosts(posts_url, true)" class="btn rounded-pill btn-yellow">Buscar</a>
                            </b-form-group>
                        </b-col>
                    </b-row>
                   
                </div>
            </div>
        </div>
        <div class="bg-sky-blue-gradient pt-5">
            <div class="foro-posts">
                <div class="container"  style="max-width: 783px;">
                    <b-row class="flex-column-reverse flex-sm-row mb-5">
                        <b-col sm="7">
                            <img class="foro-img-women" src="/images/mujer-foro.png"> 
                        </b-col>
                        <b-col sm="5" class="align-self-center">
                            <div class="foro-filtros">
                                <!-- <label class="text-center">Acerca de esta comunidad</label> -->
                                <div class="foro-counter pt-0">
                                    <div class="item">{{ postsSummaryInfo.totalPosts }}
                                        <span>Temas creados</span>
                                    </div>
                                    <div class="item">{{ postsSummaryInfo.totalPostsAuthors }} 
                                        <span>Miembros</span>
                                    </div>
                                </div>
                                <h6 class="text-center mb-4 t-bold-600 t-blue">Crea un tema</h6>
                                <b-form-group>
                                    <label for="">Título para la sección</label>
                                    <b-form-input class="input-rounded" size="lg" placeholder="Crea un tema de discusión" v-model="postTitlePreview">
                                    </b-form-input>
                                </b-form-group>
                                <!-- <b-form-group>
                                    <label for="">Categoría</label>
                                    <b-form-select class="input-rounded" v-model="filterCategory">
                                        <template #first>
                                            <b-form-select-option :value="null" >Categoría....</b-form-select-option>
                                        </template>
                                        <b-form-select-option v-for="(category,index) in postCategories" :key="index" :value="category.id">{{category.title}}</b-form-select-option>
                                    </b-form-select>
                                </b-form-group>
                                <b-form-group>
                                    <b-form-input class="input-rounded" size="lg" placeholder="Criterio de búsqueda" v-model="filterTerm">
                                    </b-form-input>
                                </b-form-group> -->
                                <b-form-group class="align-self-end text-right">
                                    <a class="btn rounded-pill btn-yellow" @click="goModalCrearTema()" >Crear</a>
                                </b-form-group>
                            </div>
                        </b-col>
                    </b-row>
                    <h1 class="title-xl text-center no-border" style="font-weight: 700;">ÚLTIMOS TEMAS CREADOS</h1>
                    <section ref="scrollContainer">
                        <button class="btn" id="btnArrowScroll" @click="btnScrollTop ? scrollTop() : scrollBottom()" :class="btnScrollTop ? 'top' : 'bottom'">
                            <img src="/images/arrow-scroll.png">
                        </button>
                        <template v-for="(post,idx) in posts_data" :id="post.id" >
                            <b-card class="foro-card mt-4 mt-lg-5">
                                <NuxtLink :to="`/inclusion-financiera/foro/${post.slug}`">
                                    <h3>{{post.title}}</h3>
                                </NuxtLink>
                               
                                <b-card-text class="text-justify">
                                    {{ post.body }}
                                </b-card-text>
                                <div class="mt-3" v-if="post  && post.files && post.files.length > 0" >
                                    <br>
                                    <b class="d-block">Descargar archivos:</b>
                                    <b-link  v-if="post  && post.files" target="_blank" class="d-block"
                                        v-for="(link,index) in post.files" 
                                        :key="index" :href="`${backUrl}${link.file}`"    >
                                        <b-icon icon="paperclip" />{{ link.filename  }}
                                    </b-link>
                                </div>
                                <div class="mt-3" v-if="post  && post.bestcomment" >
                                    
                                    <b class="d-block">Comentario:</b>
                                    <small class="foro-post-status">
                                        {{ post.bestcomment.body }}
                                        <br>
                                        Posteado por {{ post.bestcomment.name }}, {{$moment(post.bestcomment.updated_at, "YYYY-MM-DD hh:mm:ss").fromNow()}}. {{ post.bestcomment.likes }} likes
                                    </small>
                                </div>
                                <div class="text-right mt-3">
                                    <b-link class="btn btn-global btn-blank-pink pr-0"  :to="`/inclusion-financiera/foro/${post.slug}`">Ver más</b-link>
                                </div>
                            </b-card>
                            
                            <div class="foro-post-interactions">
                                <NuxtLink :to="`/inclusion-financiera/foro/${post.slug}`">
                                    <img src="/images/icon-comment.png"> {{post.comments}} comentarios
                                </NuxtLink>
                                <!-- <a @click="$bvModal.show('modal-comentarios')" class="d-sm-none">
                                    <img src="/images/icon-comment.png"> {{post.comments}} comentarios
                                </a> -->
                                <a @click="copyToClipboard(baseUrl + '/inclusion-financiera/foro/'+post.slug)" :id="'text-link-'+post.id" tabindex="0">
                                    <img src="/images/icon-link.png" > Copiar enlace
                                </a>
                                <b-tooltip :target="'text-link-'+post.id" triggers="focus" variant="info">
                                    Copiado
                                </b-tooltip>
                            </div>
                            <small  class="foro-post-status">
                                Posteado por {{ post.author }}, {{$moment(post.created_at, "YYYY-MM-DD hh:mm:ss").fromNow()}}
                            </small>
                        </template>
                        
                        <p class="paragraph-small t-gray-2 text-center"  v-if="posts_data.length > 0 && posts_url != null">
                            Mostrando {{posts_data.length}} de {{ postsSummaryInfo.totalPosts }}
                        </p>
                        <button  class="btn btn-global btn-pink mx-auto d-block m-4" 
                                @click="getPosts(posts_url, false)"
                                v-if="posts_data.length > 0 && posts_url != null"  >
                            Ver más
                        </button>
                    </section>
                </div>
            </div>
            <!-- <div class="foro-shadow"></div> -->
            <whatsapp v-if="otherPages[0].wsp_number && otherPages[0].show_wsp_number" :url="otherPages[0].wsp_number"></whatsapp>
        </div>
        <b-modal id="modal-crear-tema" modal-class="modal-rounded" scrollable hide-header centered>
            <div class="modal-close" @click="$bvModal.hide('modal-crear-tema')">
                <img src="/images/icon-close.svg">
            </div>
            <div class="d-block">
                <h1 class="title">crea un tema</h1>
                <ValidationObserver ref="frmPost">
                    <b-form-group label="Categoría">
                        <ValidationProvider name="Categoría"   
                                :rules="{excluded:null,required:true}" v-slot="{ invalid,errors, dirty }"
                                >
                            <b-form-select class="input-rounded" v-model="formPost.category" required
                                :class="invalid && dirty || errors[0] ? 'invalid-input':''" 
                            >
                                <template #first>
                                    <b-form-select-option :value="null" >Categoría....</b-form-select-option>
                                </template>
                                <b-form-select-option v-for="(category,index) in postCategories" :key="index" :value="category.id">{{category.title}}</b-form-select-option>
                            </b-form-select>
                            <span class="msg-error">{{ errors[0] }}</span>
                        </ValidationProvider>
                    </b-form-group> 
                    <b-form-group  label="Título">
                        <ValidationProvider name="Título"  rules="required|min:2" v-slot="{ errors,invalid,dirty }">
                            <b-form-input class="input-rounded"  required 
                                v-model="formPost.title" maxlength="100"
                                :class="invalid && dirty || errors[0] ? 'invalid-input':''"
                            />
                            <span class="msg-error">{{ errors[0] }}</span>
                        </ValidationProvider>
                    </b-form-group>
                    <b-form-group label="Tu nombre">
                        <ValidationProvider name="Nombre"  rules="required|min:2" v-slot="{ errors,invalid,dirty }">
                            <b-form-input class="input-rounded"  required
                                v-model="formPost.author" maxlength="50"
                                :class="invalid && dirty || errors[0] ? 'invalid-input':''"
                            />
                            <span class="msg-error">{{ errors[0] }}</span>
                        </ValidationProvider>
                    </b-form-group>
                    <b-form-group label="Archivos">
                        <ValidationProvider name="Archivo" rules="multiple_file_extension:xlsx,xls,doc,docx,ppt,pptx,txt,pdf|size:50000" v-slot="{ errors,invalid,dirty, failedRules }">
                            <b-form-file @change="validateFiles" v-model="formFiles"
                                class="input-rounded"
                                multiple 
                                placeholder="Elija un archivo o suéltelo aquí..."
                                drop-placeholder="Suelta el archivo aquí..."
                                ref="refFiles"
                                accept=".xlsx,.xls,.doc,.docx,.ppt,.pptx,.txt,.pdf"
                                :class="invalid && dirty || errors[0] ? 'invalid-input':''"
                            >
                            </b-form-file>
                            <span class="msg-error" style="position:relative !important" >
                                <span v-if="failedRules.multiple_file_extension">{{ errors[0]  }} (.xlsx,.xls,.doc,.docx,.ppt,.pptx,.txt,.pdf)</span>
                                <span v-if="failedRules.size">El campo Archivo debe ser menor a 50MB</span>   
                            </span>
                        </ValidationProvider>
                    </b-form-group>
                    <b-form-group label="Imágenes">
                        <ValidationProvider name="Imagenes" rules="multiple_file_extension:jpg,jpeg,png|size:50000" v-slot="{ errors,invalid,dirty,failedRules }">
                            <b-form-file  @change="validateFiles" v-model="formImages"
                                class="input-rounded"
                                multiple 
                                placeholder="Elija un archivo o suéltelo aquí..."
                                drop-placeholder="Suelta el archivo aquí...."
                                ref="refImages"  
                                accept="image/jpeg, image/png"
                            >
                            </b-form-file> 
                            <span class="msg-error" style="position:relative !important" >
                                <span v-if="failedRules.multiple_file_extension">{{ errors[0]  }} (.png, .jpg, .jpeg)</span>
                                <span v-if="failedRules.size">El campo Imagen debe ser menor a 50MB</span>   
                            </span>
                        </ValidationProvider>
                    </b-form-group>
                    <b-form-group label="Enlaces">
                        <b-form-row v-for="(input, index) in postLinks" :key="`linkInput-${index}`" >
                            <b-col cols="10" md="11">
                                <ValidationProvider name="URL"   :rules="{max:500, regex: /^(http:\/\/www\.|https:\/\/www\.|http:\/\/|https:\/\/)?[a-z0-9]+([\-\.]{1}[a-z0-9]+)*\.[a-z]{2,5}(:[0-9]{1,5})?(\/.*)?$/ }"  
                                        v-slot="{ errors,dirty,invalid }">
                                    <b-form-input  v-model="input.link" 
                                        class="input-rounded"  
                                        :class="invalid && dirty || errors[0] ? 'invalid-input':''"
                                    >
                                    </b-form-input>
                                    <span class="msg-error">{{ errors[0] }}</span>
                                </ValidationProvider>
                                
                            </b-col>
                            <b-col cols="2" md="1" v-if="index == postLinks.length -1">
                                <b-button variant="info" style="height: 2rem;line-height: 1;" @click="postAddLink()" >+</b-button>
                            </b-col>
                        </b-form-row>
                    </b-form-group>
                    <b-form-group label="Descripción" class="mb-0">
                        <ValidationProvider name="Descripción"  rules="required|min:2" v-slot="{ errors,invalid,dirty }">
                            <b-form-textarea row="4" class="input-rounded" placeholder="Breve descripción..." required
                                v-model="formPost.body"
                                :class="invalid && dirty || errors[0] ? 'invalid-input':''"
                                >
                            </b-form-textarea>
                            <span class="msg-error">{{ errors[0] }}</span>
                        </ValidationProvider>
                    </b-form-group>
                </ValidationObserver>
                <b-form-group class="d-flex justify-content-center mx-auto mt-4 mb-1">
                    <recaptcha class="d-block"  
                        @error="onErrorCaptcha"
                        @success="onSuccessCaptcha"
                        @expired="onExpiredCaptcha"
                    />
                    <span   class="msg-error" v-if="flagCaptchMje">Por favor completar la validación reCAPTCHA.</span>
                    
                </b-form-group>
            </div>
            <template #modal-footer>
                <div class="d-flex pb-4 px-4 align-items-center justify-content-between w-100">
                     
                    <div class="d-flex justify-content-end mt-4 mt-sm-0 buttons-footer">
                        <button class="btn rounded-pill" @click="$bvModal.hide('modal-crear-tema')">Cancelar</button>
                        <button class="btn rounded-pill btn-yellow ml-2" @click="createPost()">
                            Publicar
                        </button>
                    </div>
                </div>
            </template>
        </b-modal>
        <ModalComentarios />
    </div>
</template>
<script>
    import UsersMenu from '@/components/Globals/UsersMenu.vue'
    import CommentTextarea from '@/components/Globals/CommentTextarea.vue'
    import ListComment from '@/components/Globals/ListComment.vue'
    import ModalComentarios from '@/components/Globals/ModalComentarios.vue'
    import Whatsapp from '~/components/Globals/whatsapp.vue'
    import { ValidationObserver, ValidationProvider, extend  } from "vee-validate";
 
 
    extend('multiple_file_extension', {
        validate(value, { extensions }) {
            if (!value) {
                return true; // Don't validate if the field is empty
            }

            // Check if all selected files have valid extensions
            for (let i = 0; i < value.length; i++) {
                const extension = value[i].name.split('.').pop(); // Get the file extension
                if (!extensions.map(e => e.trim()).includes(extension.toLowerCase())) {
                    return false;
                }
            }
            return true;
        },
        params: ['extensions'],
        message: 'Todos los archivos seleccionados deben tener extensiones válidas.'
    });
 
     

    export default {
        components:{
            UsersMenu,
            CommentTextarea,
            ListComment,
            ModalComentarios,
            ValidationObserver,
            ValidationProvider,
            Whatsapp
        },
        data() {
            return {
                posts_offset:0,
                posts_limit:5,
                posts_data:[], 
                posts_url: `/posts/`,
                postsSummaryInfo:{},
                postCategories: [],
                postTitlePreview:"",
                formPost:{
                    category:null,
                    title:"",
                    body:"",
                    author:""
                },
                filterCategory: null,
                filterTerm: null, 
                baseUrl: process.env.baseUrl,
                postLinks: [{ link: "" }],
                formFiles: null,
                formImages: null,
                flagCaptchMje: false,
                flagCaptcha: false,
                btnScrollTop: false,
                backUrl: process.env.backUrl
            }
        },
        async asyncData({ $axios }) {
            const otherPages = await $axios.$get(`/other-pages/`)  
        return { otherPages }
        },
        async mounted(){

            this.posts_url = `/posts/?offset=${this.posts_offset}&limit=${this.posts_limit}`
            this.$nextTick(() => {
                    this.$nuxt.$loading.start()
                })
            this.postsSummaryInfo = await this.$axios.$get(`/posts/summary`)
            this.postCategories = await this.$axios.$get(`/posts/categories`)
            this.getPosts(this.posts_url, false);
             
        },
        created () {
            if(process.browser) {
                window.addEventListener('scroll', this.onScroll);
            }
        },
        unmounted () {
            if(process.browser) {
                window.removeEventListener('scroll', this.onScroll);
            }
        },
        methods:{
            onScroll () {
                var container = this.$refs.scrollContainer;
                this.btnScrollTop = window.scrollY > container.scrollHeight
            },
            scrollTop() {
                var container = this.$refs.scrollContainer;
                var top = container.offsetTop;
                window.scrollTo(0, top);
            },
            scrollBottom() {
                window.scrollTo(0,document.body.scrollHeight);
            },
            async getPosts(urlPage, newSearch){     
                this.$nextTick(() => {
                    this.$nuxt.$loading.start()
                })
               
                this.isEmpty = false;        
              
                if(newSearch){
                    this.posts_data = [];
                    urlPage = `/posts/?offset=${this.posts_offset}&limit=${this.posts_limit}`
                    
                    
                    if(this.filterCategory != null){
                        urlPage = urlPage + `&category_id=${this.filterCategory}`
                    }
                    if(this.filterTerm != null){
                        urlPage = urlPage + `&term=${this.filterTerm}`
                    }
                }

                var data_posts = await this.$axios.$get(urlPage)
  
                this.posts_data = this.posts_data.concat(data_posts.results.map(obj => ({ ...obj, loadComments: false })));
                this.isEmpty = (this.posts_data.length == 0) ? true : false
                this.posts_url = data_posts.next
                  
                this.$nuxt.$loading.finish()
            },
            async setCommentsCount(dataComments){

                this.posts_data =  this.posts_data.map(obj => {
                    if (obj.id === dataComments.id) {
                        return { ...obj, comments: dataComments.totalComments};
                    }
                    return obj;
                });
              
            },
            async goModalCrearTema(){
                this.formPost.title = this.postTitlePreview;
                this.$bvModal.show('modal-crear-tema')
            },
            async createPost(){
                var valid = await this.$refs.frmPost.validate();
                if(this.flagCaptcha){
                    this.flagCaptchMje = false;
                    if(valid){
                        
                    this.$nuxt.$loading.start() 
                 
                    let formData = new FormData();
                    var links = []; 

                    this.$refs.refFiles.files.forEach((file, index) => {
                        formData.append(`file_${index}`, file);
                    });
                    this.$refs.refImages.files.forEach((file, index) => {
                        formData.append(`image_${index}`, file);
                    });
                     
                    this.postLinks.forEach((_link, index) => {
                        if(_link.link.length != 0)
                            links.push({'link' : _link.link })
                    });
                     
                    formData.append('post', JSON.stringify(this.formPost));
                    formData.append('links', JSON.stringify(links));
 
                    var self = this;
 
                     this.$axios.$post(`posts/create/file/`
                                 , formData
                                 , { headers: {'Content-Type': 'multipart/form-data'} }
                             )
                         .then(function(response){
                             if(response){ 
                                 self.formPost = {
                                     category:null,
                                     title:"",
                                     body:"",
                                     author:""
                                 };
 
                                 self.posts_data = [];
                                 self.postLinks = [];
                                 self.postLinks.push({ link: "" })

                                self.formFiles = null;
                                self.formImages = null;
                                self.flagCaptchMje = false;
                                self.flagCaptcha = false;
 
                                 self.urlPage = `/posts/?offset=${self.posts_offset}&limit=${self.posts_limit}`
                                 self.getPosts(self.urlPage, false);
                                 self.$refs.frmPost.reset();  
                                 self.$bvModal.hide('modal-crear-tema')
                             }else{
                                 console.log('Algo ha sucedido..');
                             } 
                             self.$nuxt.$loading.finish()                                                                      
                         }
                     )
                       
                 }
                }else{
                    this.flagCaptchMje = true;
                }
                
            },
            copyToClipboard (url) {
                navigator.clipboard.writeText(url)
            },
            postAddLink() {
                this.postLinks.push({ link: "" })
            },
            onSuccessCaptcha (token) {
                console.log('Succeeded:', token)
                this.flagCaptchMje = false;
                this.$refs.frmPost.validate()
                 
                this.flagCaptcha = true
            },
            onExpiredCaptcha () {
                console.log('Expired token')
                this.recaptcha = "";
                this.flagCaptcha = false
            },
            onErrorCaptcha (error) {
                console.log('Error:', error)
                this.recaptcha = "";
                this.flagCaptcha = false
            },
            validateFiles() {
                this.$refs.frmPost.validate()
            }
        }
    }
</script>