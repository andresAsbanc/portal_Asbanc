<template>
    <div class="nuxt-body">
        <div class="bg-blue-gradient" id="inclusion-financiera">
            <div class="container">
                <UsersMenu />
                <h1 class="title-xl text-center no-border mb-0">La Columna de zoyla</h1>
            </div>
        </div>
        <div class="bg-gray-gradient">
            <div class="container">
                <div class="d-md-flex flex-sm-row justify-content-center align-items-center mb-5">
                    <img class="foro-img-women mx-auto mb-4 mb-lg-0 mx-md-0" src="/images/columna_Zoyla.png" style="max-height: 20rem;">
                    <div class="pl-lg-4">
                        <h6 class="subtitle t-bold-600" style="font-family: 'Barlow-bold'">Columna utilitaria de la <br class="d-none d-md-block"> Asociación de Bancos del Perú</h6>
                        <p class="paragraph-small text-justify" style="max-width: 500px;">
                            Zoyla Chamba es una emprendedora, tiene un negocio de venta de polos y vive en el norte del país. Está casada con Richard y tienen a Huguito como único hijo. 
                            Ella ha aprendido a gestionar su negocio y su hogar, por eso, ella siente que es importante compartir lo que ha aprendido en su vida a otras mamás y familias 
                            emprendedoras que día a día superan retos para sacar adelante a su familia.  
                            Revisa las historias de Zoyla y los consejos que nos deja. 
                        </p>
                    </div>
                </div>
                <b-card-group class="row" :class="screenWidth <= 768 ? 'loadMoreVersion' : ''">
                    <b-card v-for="(article,index) in zoyla_articles_data" :key="index" :value="article.id" class="card-styling three-columns">      
                        <div class="hardcode-img-card" >
                            <div class="img-card" :style="`background-image:url('${article.image}')`"></div>                        
                        </div>
                        <h3>{{article.title | truncate(100)}}</h3>      
                        <b-card-text v-html="$options.filters.truncate(article.summary,170)"></b-card-text>                     
                        <NuxtLink :to="`/inclusion-financiera/columna-zoyla/${article.slug}`" class="btn btn-global btn-blank-pink" >Leer más</NuxtLink>     
                    </b-card>     
                </b-card-group>
                <button class="btn btn-global btn-pink mx-auto d-block m-4" 
                        @click="getZoilaArticles(zoila_articles_url)"
                        v-if="zoila_articles_url != null"  >
                    Ver más
                </button> 
            </div>
		    <whatsapp v-if="otherPages[0].wsp_number && otherPages[0].show_wsp_number" :url="otherPages[0].wsp_number"></whatsapp>
        </div>
    </div>
</template>

<script>
import Whatsapp from '~/components/Globals/whatsapp.vue'
import UsersMenu from '@/components/Globals/UsersMenu.vue'
import informationTemplates from '@/components/Globals/informationTemplates'
export default {
    components:{
        Whatsapp,
        UsersMenu,
        informationTemplates
    },
    data() {
      return {
        screenWidth: process.client ? window.innerWidth : 0,
        zoila_articles_offset:0,
        zoila_articles_limit:3,
        zoyla_articles_data:[], 
        zoila_articles_url: `/zoyla/articles/?offset=${this.zoila_articles_offset}&limit=${this.zoila_articles_limit}`,
      }
    },
    async asyncData({ $axios }) {
        const otherPages = await $axios.$get(`/other-pages/`)  
    return { otherPages }
    },
    async mounted(){     
       this.getZoilaArticles(this.zoila_articles_url);
       this.$nextTick(() => {
            window.addEventListener('resize', this.onResize);
        })
   },
    beforeDestroy() { 
        window.removeEventListener('resize', this.onResize); 
    },
   filters:{
        truncate(value,length){
            length = length || 15;
            if (!value || typeof value !== "string") return "";
            if (value.length <= length) return value;
            return value.substring(0, length) + "...";
        }
    },
   methods:{
        onResize() {
            this.screenWidth = window.innerWidth
        },
       async getZoilaArticles(urlPage){     
           this.$nextTick(() => {
               this.$nuxt.$loading.start()
           })
          
           this.isEmpty = false;         
           var data_articles =   await this.$axios.$get(urlPage)

           this.zoyla_articles_data = this.zoyla_articles_data.concat(data_articles.results);
           this.isEmpty = (this.zoyla_articles_data.length == 0) ? true : false
           this.zoila_articles_url = data_articles.next
           this.$nuxt.$loading.finish()
       },
   }
}
</script>

<style lang="scss">
    .inclusion-f-header-container {
        max-width: 753px;
        margin: auto;
        @media screen and (min-width:601px)  and (max-width:900px) {
            max-width: 550px;
        }
        @media screen and (max-width:600px) {
            .banked-clients {
                padding-top: 1rem;
                gap: 1rem;
                display: flex;
                flex-direction: column;
            }
        }
    }
    .inclusion-f-header {
        position: relative;
        padding-top: 2rem;
        padding-bottom: 1rem;
        text-align: center;
        max-width: 650px;
        margin: auto;
        .title-xl {
            margin-top: 1rem;
        }
        p {
            font-weight: 500;
        }
    }
    .btn_expand {
        width: 55px;
        height:55px;
        border: 3px solid currentColor;
        border-radius: 50%;
        display: flex;
        justify-content:center;
        align-items:center;
        position: relative;
        margin: 2rem auto;
        color: #001D87;
        &__line {
            width: 4px;
            border-radius: 5px;
            height: 50%;
            background-color: currentColor;
            position:absolute;
            transition: .3s;
            &__1 {
                transform : rotate(-90deg);
                &.expanded {
                    transform : rotate(90deg);
                }
            }
            &__2 {
                &.expanded {
                    transform : rotate(90deg);
                }
            }
        }
    }
    .external-link {
        border-radius: 60px 5px;
        border: 2px solid #5BB3F3;
        padding: 40px 26px;
        a {
            color: #001D87;
            text-decoration: underline;
            font-family: 'Barlow';
            font-size: 12px;
            line-height: 1.4;
            text-align: center;
            display: block;
            font-weight: 600;
        }
    }
</style>