<template>
  <div class="prensa-section">
    <h3 class="title mt-5">{{prensa.title}}</h3>    


    <div class="dropdown-zone stadistic-zone" >
        <b-dropdown id="dropdown-asosiacion" :text="tabIndex == 0 ? this.tabInfo[0].title:this.tabInfo[1].title" class="selector-mobile mx-auto with-line">
            <b-dropdown-item class="border-bottom-0" v-show="tabIndex != 0" @click="tabIndex = 0">{{this.tabInfo[0].title}}</b-dropdown-item>            
            <b-dropdown-item class="border-bottom-0" v-show="tabIndex != 1" @click="tabIndex = 1">{{this.tabInfo[1].title}}</b-dropdown-item>            
        </b-dropdown>
    </div>
    

         <b-tabs content-class="mt-lg-4 pb-2 pt-lg-2 tab-global prensa-tab" v-model="tabIndex" justified>            
            <b-tab class="tabs-asociacion" v-for="tab in tabInfo" :key="tab.id" :title="tab.title">
                <!-- TAB NOTICIAS -->
                <div class="container" v-if="tab.id == 0">
                    <div class="incoming row pl-lg-3 pr-lg-3 pb-2 pb-md-3">
                        <div class="col-12 col-lg-6" >
                            <b-card v-for="item in newsFirst" :key="item.id" v-if="item.my_order == '1'" @click.prevent="goTo('/noticia/'+item.seo_url)" class="card-styling full-width-card prensa-cards big-full-card">      
                                <div class="hardcode-img-card big-img-card" :style="item.vertical_image ? `background-image:url('${item.vertical_image}')`:`background-image:url('/images/img_card.jpg')`">                               
                                </div>
                               <div class="card-content-text">
                                    <h3>{{item.title | truncate(100)}}</h3>
                                    <b-card-text>
                                        <span  v-html="$options.filters.truncate(item.description,100)"></span>
                                    </b-card-text> 
                                </div>                                                                                                                                        
                            </b-card>  
                        </div>
                        <div class="col-12 col-lg-6">
                            <b-card v-for="item in newsFirst" :key="item.id" v-if="item.my_order == '2' || item.my_order == '3'" @click.prevent="goTo('/noticia/'+item.seo_url)" class="card-styling full-width-card prensa-cards right-little-card mb-3">      
                                <div class="hardcode-img-card little-img-card" :style="`background-image:url('${item.horizontal_image}')`">
                                </div>
                                <div class="card-content-text">
                                    <h3>{{item.title | truncate(100)}}</h3>
                                    <b-card-text>
                                        <span  v-html="$options.filters.truncate(item.description,100)"></span>
                                    </b-card-text>
                                </div>
                                                                                                                                                                        
                            </b-card>                             
                        </div>
                    </div>
                    <!-- seccion no relevantes -->
                    <div class="container">
                        <div class="w-100 d-flex justify-content-end year-trimestral filter-order" v-if="tab.id == 0">
                            <div class="filter-year align-self-center align-self-sm-end text-center pt-4 pb-sm-4 pr-sm-0" >
                                <b-button v-b-toggle.order-1 variant="link">{{orderSelect}} <img src="/images/chevron-blue.png" alt=""></b-button>
                                <b-collapse id="order-1" class="mt-3 mt-sm-2">
                                    <b-card>                            
                                        <b-button :class="orderSelect == 'Más Recientes' ? 't-barlow-bold':''" @click.prevent="selectOrder('reciente')" size="sm">Más recientes</b-button>                                      
                                    </b-card>    
                                     <b-card>                            
                                        <b-button :class="orderSelect == 'Más Antiguos' ? 't-barlow-bold':''" @click.prevent="selectOrder('antiguo')" size="sm">Más antiguos</b-button>                                      
                                    </b-card>                                                                             
                                </b-collapse>
                            </div>
                        </div>  
                    </div>
                  
                   <CardBox :datas="news" urlIntern="noticia" v-if="tab.id == 0" :loadMoreData="true" :limitCard="maxShow"  @showMore="showMoreCard" class="mb-5 pl-4 pr-4 pl-md-5 pr-md-5 pl-lg-0 pr-lg-0 pb-lg-4" btnStyle="blank-pink" btnText="Leer notícia"  globalBtnStyle="pink" :globalBtnText="BtnCardText" />
                </div>
                <!-- TAB PERIODISTAS -->
                <div class="container pb-4 pb-sm-5 mb-4" v-if="tab.id == 1">
                       <b-card no-body class="overflow-hidden horizontal-card ml-sm-5 mr-sm-5">
                        <b-row v-for="journal in journalists.journalist" :key="journal.id" no-gutters>
                            <b-col sm="12" md="12" lg="6">
                                <b-card-body class="pt-md-5">
                                    <b-card-text class="p-sm-4">
                                        <h3>{{journal.title}}</h3>
                                        <p v-html="journal.description"></p>
                                    </b-card-text>                                
                                </b-card-body>
                            </b-col>
                            <b-col sm="12" md="12" lg="6" class="bgImg" :style="`background-image:url(${journal.image})`">                                 
                            </b-col>
                            
                        </b-row>
                    </b-card>
                    
                    <!-- seccion Nuestros voceros -->
                    <h2 class="title mt-4 mt-lg-5 mb-4">Nuestros voceros</h2>
                     <div class="accordion voceros our-voceros" role="tablist">
                        <b-card v-for="(spokesman,index) in journalists.journalist_spokesman" :key="index" no-body class="mb-1">
                            <b-card-header header-tag="header" role="tab">
                                <b-button class="accordion-btn d-flex justify-content-between" :class="`accordion-${index}`" block v-b-toggle="`accordion-${index}`">
                                    <span class="pl-sm-5 pl-3"><b>{{spokesman.name}}</b><br class="d-block d-sm-none"> {{spokesman.place}}</span>
                                    <a :href="spokesman.biography" @click.prevent="downloadImage(spokesman.biography,spokesman.name+'.pdf')">
                                        <b class="pr-3 hide-text-m">Descargar biografía </b> <b-icon icon="download" aria-hidden="true"></b-icon>
                                    </a>
                                    <span>
                                        <b-icon icon="chevron-down" class="mr-3" aria-hidden="true"></b-icon>
                                    </span>
                                </b-button>
                            </b-card-header>
                            <b-collapse :id="`accordion-${index}`" visible accordion="my-accordion" role="tabpanel">
                                <b-card-body>
                                <client-only>
                                    <VueSlickCarousel class="pt-4 ml-2 mr-2" v-bind="slickOptions">
                                        <div v-for="image in spokesman.images_spokesman" :key="image.id" class="img-square">                                        
                                            <img :src="image.image" class="img-fluid" alt="">
                                            <a :href="image.image" class="t-white download-btn" @click.prevent="downloadImage(image.image,'Img-vocero-'+image.id+'.jpg')"><b-icon icon="download" aria-hidden="true"></b-icon></a>                
                                        </div>
                                    </VueSlickCarousel>  
                                </client-only>
                                
                                </b-card-body>
                            </b-collapse>
                        </b-card>
                    </div>
                    
                    <!-- seccion fotos -->
                    <h2 class="title mt-5 mb-4">Fotos</h2>
                    <div class="photos-section text-center">
                        <div class="box-row-container">
                            <div class="box-row-item" v-for="images in paginatedPhotos" :key="images.id" :style="`background-image:url('${images.image}')`">

                                <a :href="images.image" class="t-white download-btn" @click.prevent="downloadImage(images.image,'Photo-'+images.id+'.jpg')"><b-icon icon="download" aria-hidden="true"></b-icon></a>
                                
                            </div>
                        </div>
                        <button @click="loadMorePhoto" v-if="currentPagePhoto * maxPerPage < journalists.journalist_photo.length" class="btn btn-global btn-pink mt-4">Ver más</button>
                    </div>
                    <!-- seccion videos -->
                     <h2 class="title mt-4 pt-3 mb-5">Videos</h2>
                    <div class="videos-section text-center">
                        <div class="box-row-container">   
                            <div class="box-row-item videoCard prensa-video" v-for="video in paginatedVideos" :key="video.id">
                                <video-player  :srcVideo="video.video">
                                </video-player>
                                <a @click.prevent="downloadImage(video.video,'Video'+video.id+'.mp4')" :href="video.video" class="t-white download-btn" download><b-icon icon="download" aria-hidden="true"></b-icon></a>
                            </div>                         
                            
                        </div>
                        <button @click="loadMoreVideo" v-if="currentPageVideo * maxPerPage < journalists.journalist_video.length"  class="btn btn-global btn-pink mt-2 mb-4 mt-sm-4">Ver más</button>
                    </div>
                </div>                                    
            </b-tab>
        </b-tabs>
        <whatsapp v-if="otherPages[0].wsp_number && otherPages[0].show_wsp_number" :url="otherPages[0].wsp_number"></whatsapp>        
        <div v-if="journalists.contact" class="bg-yellow-webinar prensa-bg" style="background-image:url('/images/abstract-logo-bg.svg')" :class="tabIndex == 0 ? 'd-none':''">
            <div class="container yellow-content pb-1">
                <h1>Contáctanos</h1>                
                <div class="row links prensa">
                    <div v-for="journal in journalists.contact" :key="journal.id" class="box-mailings">
                        <h4>{{journal.name}}</h4>
                        <a :href="`mailto:${journal.email}`" target="_blank"> <img src="/images/mail_blue.png"> {{journal.email}} </a>
                    </div>                    
                </div>
                
            </div>                        
        </div>
		<whatsapp v-if="otherPages[0].wsp_number && otherPages[0].show_wsp_number" :url="otherPages[0].wsp_number"></whatsapp>
  </div>
</template>

<script>
import videoPlayer from '@/components/Globals/VideoPlayer'
import CardBox from '@/components/Globals/CardBox'
import Whatsapp from '~/components/Globals/whatsapp.vue'
import { saveAs } from 'file-saver';
var FileSaver = require('file-saver');
export default {
    head() {    
          return {
              title: this.seo[0].seo_title,
              meta: [
              { charset: 'utf-8' },
              { name: 'viewport', content: 'width=device-width, initial-scale=1' },
              {
                  hid: 'description',
                  name: 'description',
                  content: this.seo[0].seo_description
              },
              {
                  hid: 'keywords',
                  name: 'keywords',
                  content: this.seo[0].seo_keyword
              },
              { hid: 'og:image', name: 'og:image', content: this.seo[0].seo_image }
              ],       
          }
    },
    data(){
        return{
            tabSelected:0,
            tabIndex:0,
            maxShow:2,
            BtnCardText:'Ver más',
            orderSelect:'Ordenar por',
            maxPerPage:3,
            currentPagePhoto:1,
            currentPageVideo:1,
            showReadMorePhoto: true,
            showReadMoreVideo: true,
            slickOptions: {
                dots: true,
                focusOnSelect: true,
                infinite: true,
                speed: 1000,
                slidesToShow: 3,
                slidesToScroll: 3,
                touchThreshold: 3,
                arrows:true,                   
                responsive: [
                    {
                    breakpoint: 1024,
                        settings: {
                            slidesToShow: 3,
                            slidesToScroll: 3,
                            infinite: true,
                            dots: true
                        }
                    },    
                    {
                        breakpoint: 900,
                        settings: {
                            slidesToShow: 2,
                            slidesToScroll: 2,
                            infinite: true,
                            dots: true
                        }
                    },   
                    {
                    breakpoint: 480,
                        settings: {
                            slidesToShow: 1,
                            slidesToScroll: 1,
                            centerMode: false,
                            arrows:false
                        }
                    }]
            },
            tabInfo:[
                {   
                    id:0,
                    title:'Noticias'                   
                },
                {   
                    id:1,
                    title:'Periodistas'                 
                }                       
            ],           
            journalists:[],
            prensa:[]
        }
    },
    async asyncData({ $axios }) {
        const seos = await $axios.$get(`/seo/`)
        const seo  = seos.filter((seo) => seo.origin == 'MEDIA')
        const salaDePrensa = await $axios.$get(`/media-content/`) 
        const journals = await $axios.$get(`/media-content/?seo_url=${salaDePrensa[0].seo_url}`) 
        const news = await $axios.$get(`/news/?order_by=-created_at`)         
        const otherPages = await $axios.$get(`/other-pages/`)
        const newsFirst = await $axios.$get(`/news/?first=true`)
        const newsAsc = await $axios.$get(`/news/?order_by=created_at`)
        const newsDesc = await $axios.$get(`/news/?order_by=-created_at`)           
        const journalists = journals[0],            
              prensa = salaDePrensa[0]              
        return { prensa,journalists,news, seo,newsAsc,newsDesc,newsFirst,otherPages }
    }, 
    filters:{
        truncate(value,length){
            length = length || 15;
            if (!value || typeof value !== "string") return "";
            if (value.length <= length) return value;
            return value.substring(0, length) + "...";
        }
    }, 
    components:{
        videoPlayer,        
        Whatsapp,
        CardBox
    },
    methods:{  
        downloadImage(file,name){
            FileSaver.saveAs(file, name);                         
        }, 
        forceFileDownload(response, title) {            
            const url = window.URL.createObjectURL(new Blob([response.data]))
            const link = document.createElement('a')
            link.href = url
            link.setAttribute('download', title)
            document.body.appendChild(link)
            link.click()
        },
        selectOrder(order){
            if(order == 'antiguo'){
                this.orderSelect = 'Más Antiguos'
                this.news = this.newsAsc
            }else if(order == 'reciente'){
                this.orderSelect = 'Más Recientes'
                this.news = this.newsDesc
            }
            this.$root.$emit('bv::toggle::collapse', 'order-1')
        },
        downloadWithAxios(url, title) {
            this.$axios({
                method: 'get',
                url,
                responseType: 'arraybuffer',
            })
                .then((response) => {
                this.forceFileDownload(response, title)
                })
                .catch(() => console.log('error occured'))
        },   
        loadMorePhoto() {
            this.currentPagePhoto += 1;
        },
        loadMoreVideo() {
            this.currentPageVideo += 1;
        },
        preSelectSection(hash){
            if(hash.includes(this.prensa.seo_url)){
                this.tabIndex = 0
                this.tabSelected = 0
            }else if(hash.includes(this.prensa.seo_url_v2)){                
                this.tabIndex = 1
                this.tabSelected = 1
            }
        },
        goTo(url){
            this.$router.push(url)
        },
        showMoreCard(){            
            var currentLength = this.news.length
            var compare = currentLength - 3
            if(Math.sign(compare) == -1){                
            }else{
                if(compare.length >= 3){                    
                    this.maxShow = this.maxShow + 3
                }else{
                    this.maxShow = this.maxShow + compare   
                    this.BtnCardText = ''                 
                }
            }
        } 
    },
    created(){
        this.preSelectSection(this.$route.hash)
        this.tabInfo[0].title = this.prensa.seo_title
        this.tabInfo[1].title = this.prensa.seo_title_v2
    },
    computed: {
        totalResults(type) {
            if(type == 'photo'){
                return Object.keys(this.journalists.journalist_photo).length;        
            }else if(type == 'video'){
                return Object.keys(this.journalists.journalist_video).length;        
            }        
        },
        pageCount() {
        return Math.ceil(this.totalResults / this.maxPerPage);
        },
        paginatedPhotos() {                         
            return this.journalists.journalist_photo.slice(0, this.currentPagePhoto * this.maxPerPage);            
        },
        paginatedVideos() {            
            return this.journalists.journalist_video.slice(0, this.currentPageVideo * this.maxPerPage);        
        },
  },
}
</script>

<style lang="scss">
.prensa-section{
    @media screen and (min-width:520px) and (max-width:900px) and (orientation:landscape){
        padding-top:30px!important;
    }
    .nav-tabs{
        max-width: 600px;
    }
    
}
.filter-order{
    @media screen and (max-width:500px){
        position:relative;
        top:-20px;
    }
}
</style>