<template>
  <div class="pt-5">        
      <loading-template v-if="loading" template="news" class="mt-5 pt-5"></loading-template>
      <div v-else class="template-info">
            <div class="breadcrump-base">
            <b-breadcrumb class="mt-sm-4 container">
                <b-breadcrumb-item to="/">
                <b-icon icon="house-door" scale="1.25" shift-v="1.25" aria-hidden="true"></b-icon>            
                </b-breadcrumb-item>                
                <b-breadcrumb-item to="/prensa" >Noticias</b-breadcrumb-item>
                <b-breadcrumb-item  active>{{ currentNews.title}}</b-breadcrumb-item>
            </b-breadcrumb>
        </div>        
        
        <div>        
            <socialfloat :url="baseUrl+'/noticia/'+currentNews.seo_url" :description="currentNews.resume" :hashtags="currentNews.seo_keyword" :titulo="currentNews.title" :socialmediaicons="socialmediaicons" :class="currentNews.related_content || currentNews.template == '8' ? 'news-socialmedia mb-0 mb-sm-1 mt-5 mt-md-1 mt-lg-5 pt-sm-3 ':'mt-5'"></socialfloat>            
        </div>
        <div id="date-news" class="container container-fluid-news pl-sm-5 date-new" :class="currentNews.related_content || currentNews.template == '8' ? 'pink-related':''">
            <span class="t-pink pl-lg-2">{{ $moment(currentNews.register_date).format('DD [de] MMMM [de] YYYY') }}</span>    
        </div>
        <div class="container container-fluid-news pl-5" v-if="currentNews.related_content || currentNews.template == '8'">
            <div class="row">
                <div class="col-12 col-lg-8">
                <h1 class="title-related t-barlow-bold"> {{ currentNews.title}}</h1>          
            </div>
            <div class="col-12 col-lg-4"></div>
            </div>
        </div>
        <div class="container-fluid container-fluid-news row">             
            <client-only>                      
                <information-templates  :class="currentNews.related_content || currentNews.template == '8' ? 'col-12 col-lg-8 content-news pb-4 pr-lg-5':''" class="container" :information="news"></information-templates>      
                <interest-info url="noticia" v-if="currentNews.related_content || currentNews.template == '8'" class="col-12 col-lg-5" :items="interestNews"></interest-info>
            </client-only>
        </div>
       
      </div>
  </div>
</template>

<script>
import socialfloat from '@/components/Globals/social-float'
import videoPlayer from '@/components/Globals/VideoPlayer'
import informationTemplates from '@/components/Globals/informationTemplates'
import interestInfo from '@/components/Globals/interestInfo.vue';
import NuxtSSRScreenSize from 'nuxt-ssr-screen-size'
import loadingTemplate from '@/components/Loading'
export default {
    mixins: [NuxtSSRScreenSize.NuxtSSRScreenSizeMixin],
    components:{
        socialfloat,
        videoPlayer,
        informationTemplates,
        NuxtSSRScreenSize,
        loadingTemplate,
        interestInfo
    },
    head() {
        if(this.currentNews){
            return {
            title: this.currentNews.seo_title,
            meta: [
                { charset: 'utf-8' },
                { name: 'viewport', content: 'width=device-width, initial-scale=1' },
                {
                    hid: 'keywords',
                    name: 'keywords',
                    content: this.currentNews.seo_keyword
                },
                {
                hid: 'description',
                name: 'description',
                content: this.currentNews.seo_description
                },        
                { hid: 'og:type', 
                name: 'og:type', 
                content: 'blog'
                },
                { hid: 'og:url', 
                name: 'og:url', 
                content: this.baseUrl+'/noticia/'+this.currentNews.seo_url
                },
                { hid: 'og:title', 
                name: 'og:title', 
                content: this.currentNews.seo_title 
                },
                { hid: 'og:description', 
                name: 'og:description', 
                content: this.currentNews.seo_description 
                },        
                { prefix:"og: http://ogp.me/ns#",
                hid: 'og:image', 
                name: 'og:image', 
                property:'og:image',
                content: this.currentNews.seo_image 
                },
                { prefix:"og: http://ogp.me/ns#",
                hid: 'og:image', 
                name: 'og:image', 
                content: this.currentNews.seo_image
                },    
                { hid: 'og:image', 
                name: 'og:image', 
                content: this.currentNews.seo_image
                },    
                { hid: 'og:image', 
                prefix: 'og:http://ogp.me/ns#', 
                property:'og:image',
                content: this.currentNews.seo_image
                },   
                { hid: 'og:image', 
                name: 'og:image', 
                content: this.currentNews.seo_image
                },             
                { hid: 'og:image', 
                name: 'og:image', 
                content: this.currentNews.seo_image
                },
                {
                hid: 'og:image:secure_url',
                property: 'og:image:secure_url',
                content: this.currentNews.seo_image
                },
                {
                hid: 'og:image:alt',
                property: 'og:image:alt',
                content: 'Asociación de Bancos del Perú'
                },
                {
                hid: 'twitter:title',
                name: 'twitter:title',
                content: this.currentNews.seo_title
                },
                {
                hid: 'twitter:description',
                name: 'twitter:description',
                content: this.currentNews.seo_description
                },
                {
                hid: 'twitter:image',
                name: 'twitter:image',
                content: this.currentNews.seo_image
                },
                {
                hid: 'twitter:image:alt',
                name: 'twitter:image:alt',
                content: 'Asociación de Bancos del Perú'
                }       
            ], 
            }
        }
    },
    data(){
        return{
            loading:false,
            baseUrl:process.env.baseUrl,
            screenWidth:'',
            news:[],            
        }
    },
    async asyncData({ $axios, route }) {
        const news = await $axios.$get(`/news/?seo_url=${route.params.slug}`)           
        const interestNews = await $axios.$get(`/news/?avoid_seo_url=${route.params.slug}`)    
        const currentNews = news[0]
        const data = await $axios.$get(`/socialmediaicons/`); // Add API call here
        const socialmediaicons = data[0]
        return { news, interestNews,currentNews, socialmediaicons }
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
        start() {
            this.loading = true
        },
        finish() {
            this.loading = false
        }
    },
    watch:{
      '$vssWidth': function(newVal,oldVal){
        this.screenWidth = newVal
      }
    },
    created(){
        this.screenWidth = this.$vssWidth
        this.start()
    },
    mounted() {
        this.$nextTick(() => {
            this.$nuxt.$loading.start()            
            setTimeout(() => this.$nuxt.$loading.finish(), 2500)
            this.finish()
        })

        // Ensure the code runs only on the client
        if (process.client) {
            document.addEventListener('scroll', function () {
                const visual_placeholder = document.querySelector('.breadcrump-base');
                const socialIcons = document.querySelector('.float-socials.news-socialmedia');

                if (!visual_placeholder || !socialIcons) return; // Ensure elements exist

                const rect = visual_placeholder.getBoundingClientRect();

                // Add or remove `scrolled` class based on #date-news visibility
                if (rect.bottom < 0) {
                    socialIcons.classList.add('scrolled'); // Add class when out of view
                } else {
                    socialIcons.classList.remove('scrolled'); // Remove class when in view
                }
            });
        }
    }
}
</script>

<style lang="scss">
</style>