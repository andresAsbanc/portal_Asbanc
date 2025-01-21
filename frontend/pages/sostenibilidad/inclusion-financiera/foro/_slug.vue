<template>
    <div>
        <div class="bg-blue-gradient">
            <div class="container">
                <UsersMenu />
                <h1 class="title-xl text-center no-border mb-0">Comentarios</h1>
            </div>
        </div>
        <div class="bg-sky-blue-gradient pt-5">
            <div class="foro-posts">
                <div class="container"  style="max-width: 783px;">
                    <!-- <h1 class="title-xl text-center no-border" style="font-weight: 700;">ÚLTIMOS TEMAS CREADOS</h1> -->
                    <template   >
                        <b-card class="foro-card">
                            <h3>{{post.title}}</h3>
                            <b-card-text class="text-justify">
                                {{ post.body }}
                                <div class="mt-3" v-if="post  && post.files.length > 0" >
                                    <br>
                                    <b class="d-block">Descargar archivos:</b>
                                    <b-link  v-if="post  && post.files" :href="`${backUrl}${link.file}`"   target="_blank" 
                                        v-for="(link,index) in post.files.filter(o => {return o.type === 1 })" :key="index"  class="d-block">
                                        <b-icon icon="paperclip" />{{ link.filename  }}
                                    </b-link>
                                </div>
                                <div class="mt-3" v-if="post  && post.links.length > 0" >
                                    <b class="d-block">Enlaces:</b>
                                    <b-link  v-if="post && post.links" v-for="(link,index) in post.links" :key="index"  class="d-block" target="_blank" 
                                        :href="link.link">{{ link.link }}
                                    </b-link>
                                </div>
                                <b-carousel class="mt-4"  v-if="post  && post.files.length > 0"
                                    fade
                                    indicators
                                    img-height="480"
                                >
                                <b-carousel-slide v-if="post && post.files"
                                        v-for="(link,index) in post.files.filter(o => {return o.type === 2 })" :key="index"  
                                        :img-src="`${backUrl}${link.file}`">
                                </b-carousel-slide>
                                     
                                </b-carousel>
                            </b-card-text>

                            
                        </b-card>
                        <div class="foro-post-interactions">
                            <a @click="post.loadComments = !post.loadComments">
                                <img src="/images/icon-comment.png"> {{post.comments}} comentarios
                            </a>
                            <a  @click="copyToClipboard(baseUrl +'/sostenibilidad/inclusion-financiera/foro/'+post.slug)">
                                <img src="/images/icon-link.png"> Copiar enlace
                            </a>
                        </div>
                        <small  class="foro-post-status">
                            Posteado por {{ post.author }}, {{$moment(post.created_at, "YYYY-MM-DD hh:mm:ss").fromNow()}}
                        </small>
                        <template v-if="post.id" >
                            <ListComment :id-post="post.id" @updateCommentsCount="setCommentsCount" />
                        </template>
                    </template>
                      
                </div>
            </div>
            <!-- <div class="foro-shadow"></div> -->
        </div>
        <ModalComentarios />
    </div>
</template>
<script>
    import UsersMenu from '@/components/Globals/UsersMenu.vue'
    import CommentTextarea from '@/components/Globals/CommentTextarea.vue'
    import ListComment from '@/components/Globals/ListComment.vue'
    //import ModalComentarios from '@/components/Globals/ModalComentarios.vue'
    export default {
        components:{
            UsersMenu,
            CommentTextarea,
            ListComment,
        },
        data() {
            return {
                baseUrl: process.env.baseUrl,
                backUrl: process.env.backUrl,
                post:{files:[], links:[]}
            }
        },
        async mounted(){
             
            var slug = this.$route.params.slug;
            this.getPost(slug);
             
        },
        methods:{
            async getPost(slug){     
                this.$nextTick(() => {
                    this.$nuxt.$loading.start()
                })
                     
 
                this.post = await this.$axios.$get(`/posts/${slug}`)
                this.post.loadComments = true;
   
                this.$nuxt.$loading.finish()
            },
            async setCommentsCount(dataComments){
                this.post.comments = dataComments.totalComments;
            },
            copyToClipboard (url) {
                 
                navigator.clipboard.writeText(url)
            }
        }
    }
</script>