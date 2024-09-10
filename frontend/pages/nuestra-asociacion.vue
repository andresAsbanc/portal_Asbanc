<template>
  <div class="pt-5 container-fluid p-0 our-asociation">
      <client-only>
        <h3 class="title  mt-2 mt-lg-5">{{ seo[0].seo_title }}</h3>        
        <div class="dropdown-zone" v-if="about && union && regulation">
            <b-dropdown id="dropdown-asosiacion" :text="tabSelected == 0 ? about.seo_title: tabSelected == 1 ? union.seo_title:regulation.seo_title" class="d-block d-md-none mx-auto with-line">
                <b-dropdown-item v-show="tabSelected != 0" @click="tabSelected = 0">{{about.seo_title}}</b-dropdown-item>
                <b-dropdown-item :class="tabSelected == 2 ? 'border-bottom-0':''" v-show="tabSelected != 1" @click="tabSelected = 1">{{union.seo_title}} </b-dropdown-item>
                <b-dropdown-item v-show="tabSelected != 2" @click="tabSelected = 2">{{regulation.seo_title}}</b-dropdown-item>            
            </b-dropdown>
        </div>
        
        <b-tabs content-class="mt-2 mt-md-4 pt-sm-3 tab-global" v-model="tabSelected" justified>
            
            <b-tab v-if="about" class="tabs-asociacion" :title="about.seo_title" active>
                <div class="row w-100 principal-content pt-sm-5">
                    <div class="col-12 col-lg-6 p-lg-5 d-flex justify-content-center justify-content-lg-end">                        
                        <p class="text-principal text-left p-3 p-sm-5 mt-4 t-blue" v-html="about.text"></p>
                    </div>
                    <div class="col-12 col-lg-6 pr-0 know-asbanc-img-content mt-sm-4" :style="`background-image:url(${about.image})`">
                        <!-- <img  class="img-border conoce-asbanc-img" alt="" srcset=""> -->
                    </div>
                </div>
                <div class="yellow-info">
                    <div class="row">
                        <div class="card-resume col-sm-4 col-12" v-for="begin in about.beginning" :key="begin.id">
                            <img :src="begin.image" alt="" srcset="">
                            <h5>{{begin.title}}</h5>
                            <p v-html="begin.text"></p>                            
                            <a :href="begin.file" v-if="begin.file" @click.prevent="downloadImage(begin.file,begin.title+'.pdf')">Descargar <img src="/images/download.png" alt="" class="download"></a>
                        </div>                        
                    </div>
                </div>
                <div class="celeste-info">
                    <div class="row">
                        <div class="card-resume col-sm-7 col-12" v-if="about.ourassociationsextra[0]">
                            <img :src="about.ourassociationsextra[0].image" alt="" srcset="">
                            <h5>{{about.ourassociationsextra[0].title}}</h5>
                            <p v-html="about.ourassociationsextra[0].text"></p>
                            <a v-if="about.ourassociationsextra[0].file" :href="about.ourassociationsextra[0].file" @click.prevent="downloadImage(about.ourassociationsextra[0].file,about.ourassociationsextra[0].title+'.pdf')">Descargar acuerdos <img src="/images/download.png" alt="" class="download"></a>
                        </div>
                    </div>
                </div>
                <section v-if="about.listassociations.length" class="asociados pt-5">
                    <h3 v-if="about.associations.length" class="title">{{about.associations[0].title}}</h3>
                    <p v-if="about.associations.length" class="t-blue asociados-text text-center mx-auto pb-4" v-html="about.associations[0].description"></p>
                    <b-tabs v-if="about.listassociations.length" content-class="mt-4 mb-5 container" justified>
                        <b-tab title="Activos" v-if="ActiveListAssociations.length" active>    
                            <VueSlickCarousel :centerMode="ActiveListAssociations.length < 4 ? true:false" class="pt-4" v-bind="slickOptions" >
                                <div v-for="activo in ActiveListAssociations" :key="activo.id"><a :href="activo.url" target="blank"><img :src="activo.logo" alt=""></a></div>                        
                            </VueSlickCarousel>                   
                        </b-tab>
                        <b-tab title="Adherentes" v-if="AdherentListAssociations.length">
                            <VueSlickCarousel :centerMode="AdherentListAssociations.length < 4 ? true:false" class="pt-4" v-bind="slickOptions">
                                    <div v-for="activo in AdherentListAssociations" :key="activo.id" v-show="activo.group != 'ACTIVE'"><a :href="activo.url" target="blank"><img :src="activo.logo" alt=""></a></div>                        
                            </VueSlickCarousel>   
                        </b-tab>

                    </b-tabs>
                </section>
                <section v-if="about.ourhistories.length" ref="ourhistory" class="timeline-section" :class="!about.ourmemories.length ? 'rounded-bottom-timeline':''" :style="`background-image:url('${historyBackground}')`">
                    <div class="container">
                        <h3 class="title text-white pt-5 mb-5">Nuestra historia</h3>
                        <swiper @slideChange="onSlideChange" v-if="about.ourhistories.length" ref="myHistory" class="swiper mt-3" :options="timelineSwiper">
                                <swiper-slide v-for="timeline in about.ourhistories" :key="timeline.id">
                                    <div class="timeline-box">
                                        <h5>{{timeline.year}}</h5>
                                        <div class="box"></div>   
                                        <div class="timeline-information">
                                            <p v-html="$options.filters.truncate(timeline.text,150)"></p>
                                        </div>

                                    </div>
                                </swiper-slide>
                                 
                                <div class="swiper-button-prev timeline-prev" slot="button-prev"></div>
                                <div class="swiper-button-next timeline-next" slot="button-next"></div>               
                        </swiper>
                    </div>
                </section>
                <section v-if="about.ourmemories.length" class="memories-section" style="background-image:url('/images/abstract-logo-bg.svg')">
                    <div class="container">
                        <h3 class="title t-white pt-5 pb-4 pb-sm-5">Memorias <br class="d-block d-sm-none"> anuales</h3>
                        <VueSlickCarousel :centerMode="about.ourmemories.length < 4 ? true:false" class="pt-4" v-bind="slickOptionsBooks">                                                        
                            <div  v-for="memory in about.ourmemories" :key="memory.id" class="swiper-description-box" >
                                <a @click="downloadImage(memory.file,memory.title+'.pdf')" class="anchormemories d-block d-sm-none"></a>
                                <a :href="memory.file" target="blank" @click="downloadImage(memory.file,memory.title+'.pdf')">
                                    <img class="book-img"  @click="alert('test')" v-b-tooltip.hover="{ customClass: 'pink-tooltip' }" :title="memory.title"  :src="memory.image">
                                </a>
                            </div>                        
                        </VueSlickCarousel>  
                    </div>
                </section>
            </b-tab>

                <!-- actividad gremial -->
            <b-tab v-if="union" :title="union.seo_title" class="tab-comite">
                <h3 class="title title-tab">Comités estratégicos</h3>
                <div class="container">
                    
                    <template v-if="screenWidth > 1024">                        
                        <cards-toggle  :comites="union.list_committee_strategy.slice(0,3)"></cards-toggle>
                        <cards-toggle  :comites="union.list_committee_strategy.slice(3,6)"></cards-toggle>
                    </template>
                    <template v-else-if="screenWidth > 767 && screenWidth < 1025">                    
                        <cards-toggle class="pb-4 pb-lg-0" :comites="union.list_committee_strategy"></cards-toggle>
                    </template>
                    <template v-else-if="screenWidth < 767">                        
                            <b-card-group class="mobile-toggle-cards" columns>
                                <VueSlickCarousel class="pt-4" v-bind="slickToggle">                            
                            <b-card class="card-styling card-toggles" v-for="(comite,index) in union.list_committee_strategy" :key="comite.id">
                                <div :id="`hardcode${comite.id}`" class="hardcode-img-card">
                                <img :src="comite.image" class="icon-image" alt="img">          
                                </div>
                                <h5>{{comite.title}}</h5>
                                <b-card-text>
                                    <b-button @click.prevent="isOpen(comite.id,index)" class="btn btn-global btn-blank-pink" v-b-toggle="`my-collapse-${comite.id}`">
                                        <span class="when-closed">Ver más</span>
                                    </b-button>
                                    <b-collapse :id="`my-collapse-${comite.id}`" class="mt-2">
                                        <b-card><p v-html="comite.text"></p>
                                            <hr>
                                            <p v-html="comite.group"></p>

                                        <b-button @click.prevent="isOpen(comite.id,index)" class="btn btn-global btn-blank-pink" v-b-toggle="`my-collapse-${comite.id}`">
                                        <span class="when-open">Ver menos</span>
                                        </b-button>
                                        </b-card>
                                        
                                    </b-collapse>            
                                </b-card-text>        
                            </b-card>     
                            </VueSlickCarousel>  
                            </b-card-group>
                        
                    </template>


                    <section class="notify-box yellow-content mt-lg-5" style="background-image:url('/images/abstract-logo-bg.svg')">
                        <div class="container text-center">
                            <h3> {{union.title_good_practices}}</h3>
                            <p v-html="union.text_good_practices"></p>
                            <a v-if="union.file_good_practices.length" :href="union.file_good_practices" target="_blank" class="text-center p-3 pt-4" >Ver más <img src="/images/world.svg" alt=""></a>
                        </div>
                    </section>

                    <section class="gerentes pt-4">
                        <h3 class="title">{{union.title_manager}}</h3>
                        <VueSlickCarousel :centerMode="union.list_manager.length < 4 ? true:false" class="pt-4" v-bind="slickGerente">                            
                            <div class="swiper-description-box" v-for="manager in union.list_manager" :key="manager.id"  >
                                <img :src="manager.image" alt="">
                                <div class="swiper-description-box--text">
                                    <h5>{{manager.name}}</h5>
                                    <span>{{manager.ubication}}</span>
                                </div>    
                            </div>                        
                        </VueSlickCarousel>                          
                    </section>                 
                </div>
                <section class="convenios mt-5 pt-5" v-if="union.list_covenants_peru.length">
                    <div class="container">
                        <h3 class="title">{{union.title_covenants_peru}}</h3>
                        <VueSlickCarousel :centerMode="union.list_covenants_peru.length < 4 ? true:false"  class="pt-4 show-hide-item" v-bind="slickConvenios">                            
                            <div class="swiper-description-box" v-for="covenant in union.list_covenants_peru" :key="covenant.id"  >
                                <div class="image-content">
                                    <img :src="covenant.image" alt="">
                                </div>
                                <div class="swiper-description-box--text">
                                    <h5>{{covenant.entity}}</h5>
                                    <span>{{covenant.text}}</span>
                                </div>    
                            </div>                        
                        </VueSlickCarousel>  
                    </div>                        
                </section>
                <section class="convenios white mt-5" v-if="union.list_covenants_external.length">
                    <div class="container pt-lg-4">
                        <h3 class="title">{{union.title_covenants_external}}</h3>
                        <VueSlickCarousel :centerMode="union.list_covenants_external.length < 4 ? true:false"  class="pt-4 show-hide-item" v-bind="slickConvenios">                            
                           <div class="swiper-description-box" v-for="covenant in union.list_covenants_external" :key="covenant.id"  >
                                <div class="image-content">
                                    <img :src="covenant.image" alt="">
                                </div>
                                <div class="swiper-description-box--text">
                                    <h5>{{covenant.entity}}</h5>
                                    <span>{{covenant.text}}</span>
                                </div>    
                            </div>                       
                        </VueSlickCarousel>  
                    </div>                        
                </section>
            </b-tab>

                <!-- regulacion -->
            <b-tab v-if="regulation" :title="regulation.seo_title">
                <div class="container">
                    <section class="notify-box blue-content" style="background-image:url('/images/abstract-logo-bg.svg')">
                        <div class="container">
                            <h3 class="text-center text-lg-left">{{regulation.new_title}}</h3>
                            <p class="pt-4" v-html="regulation.new_text">

                            </p>
                        </div>
                    </section>
                    <section class="tips-one-slide pink-pagination mt-lg-4 mb-lg-5">
                        <VueSlickCarousel class="pt-4" v-bind="slickOne">                                                                       
                            <div class="card mb-3" v-for="list in regulation.list_regulations" :key="list.id">
                                <div class="row">
                                    <div class="col-12 col-md-3">
                                        <img :src="list.image" class="card-img" :alt="list.title">
                                    </div>
                                    <div class="col-12 col-md-8">
                                        <div class="card-body">
                                            <h5 class="card-title">{{ list.title}}</h5>
                                            <p class="card-text" v-html="list.text"></p>                                            
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </VueSlickCarousel>  
                    </section>
                </div>
                <section class="bg-yellow">
                    <div class="container">
                        <h5>{{regulation.old_title}}</h5>
                       <p class="pt-4" v-html="regulation.old_text"></p>
                    </div>
                </section>
            </b-tab>            
        </b-tabs>
      </client-only>
	  <whatsapp v-if="otherPages[0].wsp_number && otherPages[0].show_wsp_number" :url="otherPages[0].wsp_number"></whatsapp>
  </div>
</template>

<script>
import cardsToggle from '@/components/Globals/CardsBoxToggle';
import videoPlayer from '@/components/Globals/VideoPlayer';
import Whatsapp from '~/components/Globals/whatsapp.vue'
var FileSaver = require('file-saver');
  import NuxtSSRScreenSize from 'nuxt-ssr-screen-size'
export default {
  mixins: [NuxtSSRScreenSize.NuxtSSRScreenSizeMixin],
        components:{
            cardsToggle,
            videoPlayer,
			Whatsapp
        },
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
        async asyncData({ $axios }) {
            const seos = await $axios.$get(`/seo/`)
            const abo = await $axios.$get(`/about/`) 
            const regu = await $axios.$get(`/regulation/`)        
            const uni = await $axios.$get(`/union-activitie/`)   
            const seo  = seos.filter((seo) => seo.origin == 'OURASSOCIATION')      
			const otherPages = await $axios.$get(`/other-pages/`)			
            const about = abo[0],
                regulation = regu[0],
                union = uni[0]              
        return { about,regulation,union, seo, otherPages }
        },       
        mounted(){
            var hash = this.$route.hash
            setTimeout(() => {
                this.preSelectSection(this.$route.hash)
            }, 100);
            this.historyBackground = this.about.ourhistories[0].image
        },
        created(){            
            this.screenWidth = this.$vssWidth
        },
        filters:{
            truncate(value,length){
                length = length || 15;
                if (!value || typeof value !== "string") return "";
                if (value.length <= length) return value;
                return value.substring(0, length) + "...";
            }
        },
        watch:{
            '$vssWidth': function(newVal,oldVal){
                this.screenWidth = newVal
            }
        },
        computed:{
            ActiveListAssociations(){
                var actives = this.about.listassociations.filter(function(association) { 
                    return association.group.includes('ACTIVE')
                    })
                return actives;
            },
            AdherentListAssociations(){
                var actives = this.about.listassociations.filter(function(association) { 
                    return association.group.includes('ADHERENTS')
                    })
                return actives;
            }
        },
        methods:{
            isOpen(id,index){                     
                setTimeout(() => {        
                    var el = document.getElementById(`hardcode${id}`);        
                    el.classList.toggle('active');        
                }, 1)
            },
            downloadImage(file,name){
                FileSaver.saveAs(file, name);                         
            }, 
            forceFileDownload(response, title) {
                console.log(title)
                const url = window.URL.createObjectURL(new Blob([response.data]))
                const link = document.createElement('a')
                link.href = url
                link.setAttribute('download', title)
                document.body.appendChild(link)
                link.click()
            },
             preSelectSection(hash){                 
                if(hash.includes(this.union.seo_url)){
                    this.tabSelected = 1
                }else if(hash.includes(this.regulation.seo_url)){
                    this.tabSelected = 2
                }else if(hash.includes(this.about.seo_url)){
                    this.tabSelected = 0
                }
            },
            onSlideChange() {
                let index = this.$refs.myHistory.$swiper.activeIndex;
                this.historyBackground = this.about.ourhistories[index].image                 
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
            } 
        },
        data() {
        return {
            about:[],
            union:[],
            regulation:[],
            tabSelected:0,
            screenWidth:null,
            historyIndex:0,
            historyBackground:'',
            swiperOption: {
                slidesPerView: 4,
                spaceBetween: 0,
                pagination: {
                    el: '.first-swiper',
                    clickable: true
                },
                navigation:{
                    nextEl: '.first-next',
                    prevEl: '.first-prev'
                },
                  breakpoints: {
                    640: {
                    slidesPerView: 1,
                    spaceBetween: 20,
                    },
                    768: {
                    slidesPerView: 3,
                    spaceBetween: 40,
                    },
                    1024: {
                    slidesPerView: 4,
                    spaceBetween: 50,
                    },
                }
            },
            swiperOptionTwo: {
            slidesPerView: 4,
            spaceBetween: 0,
            pagination: {
                el: '.second-swiper',
                clickable: true
            },
            navigation:{
                nextEl: '.second-next',
                prevEl: '.second-prev'
            }
            },
            timelineSwiper:{
                slidesPerView: 5,
                spaceBetween: 10,
                centeredSlides: true,
                allowTouchMove:true,
                slideToClickedSlide:true,
                autoplay:{
                    delay:10000
                },
                lazy: true,
                navigation:{
                nextEl: '.timeline-next',
                prevEl: '.timeline-prev'
                },
                 breakpoints: {
                    // when window width is >= 320px
                    320: {
                    slidesPerView: 3,
                    spaceBetween: 10
                    },
                    // when window width is >= 480px
                    480: {
                    slidesPerView: 3,
                    spaceBetween: 10
                    },
                    // when window width is >= 640px
                    640: {
                    slidesPerView: 3,
                    spaceBetween: 10
                    },
                    769: {
                    slidesPerView: 5,
                    spaceBetween: 10
                    }
                }      
            },
            slickOptionsBooks: {
                dots: false,
                focusOnSelect: false,
                infinite: false,
                speed: 500,
                slidesToShow: 4,
                slidesToScroll: 4,
                touchThreshold: 1,                
                arrows:true,                   
                responsive: [
                    {
                    breakpoint: 1024,
                        settings: {
                            slidesToShow: 3,
                            slidesToScroll: 3,
                            infinite: true,                            
                        }
                    },      
                    {
                    breakpoint: 700,
                        settings: {
                            slidesToShow: 2,
                            slidesToScroll: 2,
                            infinite: true,                            
                        }
                    },    
                    {
                    breakpoint: 480,
                        settings: {
                            slidesToShow: 1,
                            slidesToScroll: 1,
                            centerMode: false,
                            arrows:true,                            
                        }
                    }]
            },
            slickOptions: {
                dots: false,
                focusOnSelect: false,
                infinite: false,
                speed: 500,
                slidesToShow: 4,
                slidesToScroll: 4,
                touchThreshold: 4,                
                arrows:true,                   
                responsive: [
                    {
                    breakpoint: 1024,
                        settings: {
                            slidesToShow: 3,
                            slidesToScroll: 3,
                            infinite: true,                            
                        }
                    },  
                    {
                    breakpoint: 768,
                        settings: {
                            slidesToShow: 2,
                            slidesToScroll: 2,
                            infinite: true,                            
                        }
                    },
                    {
                    breakpoint: 700,
                        settings: {
                            slidesToShow: 2,
                            slidesToScroll: 2,
                            infinite: true,
                            centerMode: false,                            
                        }
                    },         
                    {
                    breakpoint: 480,
                        settings: {
                            slidesToShow: 1,
                            slidesToScroll: 1,
                            centerMode: false,
                            arrows:true
                        }
                    }]
            },
            slickConvenios: {
                dots: false,
                focusOnSelect: false,
                infinite: false,
                speed: 500,
                slidesToShow: 4,
                slidesToScroll: 4,
                touchThreshold: 1,                
                arrows:true,                   
                responsive: [
                    {
                    breakpoint: 1024,
                        settings: {
                            slidesToShow: 3,
                            slidesToScroll: 3,
                            infinite: true,                            
                        }
                    }, 
                     {
                        breakpoint: 900,
                        settings: {
                            slidesToShow: 2,
                            slidesToScroll: 2,
                            infinite: true,
                        }
                    },    
                    {
                        breakpoint: 769,
                        settings: {
                            slidesToShow: 2,
                            slidesToScroll: 2,
                            infinite: true,
                        }
                    },       
                    {
                    breakpoint: 580,
                        settings: {
                            slidesToShow: 1,
                            slidesToScroll: 1,                                                                              
                        }
                    }]
            },
            slickToggle:{
                dots: false,                
                infinite: true,
                speed: 500,
                slidesToShow: 1,
                slidesToScroll: 1,
                touchThreshold: 1,
                arrows:true,
                responsive: [
                    {
                    breakpoint: 900,
                        settings: {
                            slidesToShow: 2,
                            slidesToScroll: 2,
                            infinite: true,
                            dots: false,
                            arrows:true

                        }
                    },          
                    {
                    breakpoint: 600,
                        settings: {
                            slidesToShow: 1,
                            slidesToScroll: 1,
                            centerMode: false,
                            arrows:true                            
                        }
                    }]
            },
            slickGerente: {
                dots: true,
                focusOnSelect: true,
                infinite: true,
                speed: 500,
                slidesToShow: 4,
                slidesToScroll: 4,
                touchThreshold: 4,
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
                    breakpoint: 480,
                        settings: {
                            slidesToShow: 2,
                            slidesToScroll: 2,
                            centerMode: false,
                            arrows:false
                        }
                    }]
            },
            slickOne:{
                dots: true,
                arrows:true, 
                infinite: true,
            }

        }
        }
    }
</script>

<style lang="scss">
.yellow-info{    
    background-image: url('/images/yellow-rectangle.svg');
    background-size: 92%;
    background-repeat: no-repeat;
    background-position-x: right;
    padding: 4% 5% 4% 14%;
    @media screen and (min-width:1301px) and (max-width:1400px){
        padding: 4% 5% 2% 14%;
    }
    @media screen and (min-width:1270px) and (max-width:1300px){
        padding:4% 5% 2% 14%;
        background-size: 96%;
    }
    @media screen and (min-width:1270px){
        .card-resume{
            padding:5px 25px;
            p{
                font-size: .9rem;
            }
        }
    }
    @media screen and (min-width:767px) and (max-width:769px) and (orientation: portrait){
        padding:5% 2%;
        background-color:#F4D500;
    }
    @media screen and (min-width:1022px) and (max-width:1025px) and (orientation: landscape){
        padding:5% 2%;
        background-color:#F4D500;
    }
    @media screen and (min-width:501px) and (max-width:900px) and (orientation: landscape){
        padding:5% 2%;
        background-color:#F4D500;
        .row{
            width:100%;
            margin:auto;
            p{             
             padding:5px 10px 5px;           
            }
        }
    }
    @media screen and (max-width:500px){
        background-color:#F4D500;
        padding:10% 5% 4%;
    }
}

.celeste-info{    
    background-image: url('/images/celeste-rectangle.svg');
    background-size: contain;
    background-repeat: no-repeat;
    padding: 4% 10%;
    
    @media screen and (min-width:767px) and (max-width:769px) and (orientation: portrait){   
        background-color: #4FC5E9;
        padding: 5% 17% 3%!important;
        border-radius:0px 0px 50px;
    }
    @media screen and (min-width:1919px){
        padding:6% 10% 5% 19%;
    }
    @media screen and (min-width:1368px) and (max-width:1600px){ 
        padding:4% 20%;
    }
    @media screen and (max-width:1367px){
        background-size: contain;
        padding: 6% 16% 6%;
       
    }
    @media screen and (min-width:1022px) and (max-width:1025px) and (orientation: landscape){
        padding: 5% 17% 6%;        
    }
    @media screen and (min-width:801px) and (max-width:900px) and (orientation: landscape){
        padding: 5% 17% 4.3%;
    }
    @media screen and (min-width:501px) and (max-width:800px) and (orientation: landscape){
        padding:3% 0% 7%;
        border-radius:0px 0px 50px;
    }
    @media screen and (min-width:1350px) and (max-width:1367px){
        .row{
            padding-left:70px;
        }
    }  
    @media screen and (max-width:766px){
        background-color:#4FC5E9;
        padding:10% 5% 5%;        
        border-radius:0px 0px 50px;
    }
    .card-resume {
        max-width: 400px;
        @media screen and (min-width:1919px){
            max-width: 400px;
        }
        @media screen and (min-width:1022px) and (max-width:1025px) and (orientation: landscape){ 
            margin-left:5%;
        }
        @media screen and (min-width:767px) and (max-width:769px) and (orientation: portrait){   
            margin:auto;
        } 
        @media screen and (min-width:500px) and (max-width:895px) and (orientation:landscape){
            margin: auto;
            max-width:500px;
            width:500px;
        }
        p,a{
            width: 500px;
            margin:0 auto;
            padding-bottom:15px;
            padding-right:50px;
            @media screen and (min-width:1600px){
                width:664px;
                margin-left: -60px;
            }
            @media screen and (min-width:1025px){
                width:600px;
                margin-left:-50px;
            }            
            @media screen and (max-width:768px){
                padding-right: 10px;
                width:100%;
                margin: auto;
            }
        }
        p{
            text-align: left;
            @media screen and (min-width:1022px) and (max-width:1025px) and (orientation: landscape){ 
                margin-left:-30px;
            }           
        }
        a{
            @media screen and (min-width:1919px){
                display:block;
                margin: auto;
                margin-left:-100px;
            }
            @media screen and (min-width:1025px){
                width:600px;
                margin-left:-100px;
            }
            @media screen and (min-width:1022px) and (max-width:1025px) and (orientation: landscape){ 
                margin-left:-60px;
            }
            @media screen and (max-width:768px){
                text-align: center;
                display: block;
                .bi{
                    margin-left:10px;
                }
            }
        }
        
        img{            
            @media screen and (max-width:600px){
                height:auto;                
            }
        }
    }
}

.slick-prev:before {
    content: "";
    background-image: url('../static/images/arrow-left.svg')!important;
    font-size: 22px;
    color:#001D85!important;
    width: 14px;
    height: 24px;
    display: block;
    @media screen and (max-width:600px) {
        margin-top:-25px;
    }
}
.slick-next:before {
  content: "";
    background-image: url('../static/images/arrow-right.svg')!important;
    font-size: 22px;
    color:#001D85!important;
    width: 14px;
    height: 24px;
    display: block;
    @media screen and (max-width:600px) {
        margin-top:-25px;
    }
}
.show-hide-item .slick-list .slick-track .slick-slide div div{
    display: inline-flex!important;
    width:100%;
    flex-direction: column;
}
.our-asociation{
    @media screen and (max-width:320px) {
        margin-right: -0.6px;
        overflow-x: hidden;
    }
}
</style>