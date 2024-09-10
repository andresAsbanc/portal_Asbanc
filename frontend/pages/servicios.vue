<template>
  <div class="pt-5 ">          
      <div class="container pt-4 pt-sm-3 pt-md-3 pt-lg-5 pb-0 mb-3">
            <h1 class="title title-service mb-0">
                Servicios
            </h1>  
        <div class="dropdown-zone mb-2">
            <b-dropdown id="dropdown-asosiacion" :text="tabInfo[tabIndex].title" class="d-block d-md-none mx-auto with-line">
                <b-dropdown-item :class="tab.title == tabInfo[tabIndex].title ? 'selected':''" v-for="tab in tabInfo" :key="tab.id" @click="tabIndex = tab.id">{{tab.title}}</b-dropdown-item>              
            </b-dropdown>
        </div>
          <b-tabs nav-class="service-section" content-class="mt-sm-0 mt-lg-4 mb-5 pt-sm-4 tab-global services-tabs" :class="currentLengthService == 0 ? 'empty-service':''" v-model="tabIndex" justified>
            
            <b-tab @click.prevent="currentLengthCards(tab.id)" class="tabs-asociacion" :class="currentLengthService == 0 ? 'space-blank':''" v-for="tab in type" :key="tab.id" :title="tab.name">
              <client-only>
                  <b-card-group class="row">
                      <template v-if="service1 != null">
                        <b-card  v-for="service in service1.slice(0,maxShow1)" :key="service.id" v-show="tab.id == service.type"  class="card-styling three-columns-service">                            
                          <div class="hardcode-img-card">
                          <img v-if="service.image" :src="service.image" alt="img">
                          <video-player class="videoCard" v-else-if="service.video" :srcVideo="service.video.file"></video-player>
                          
                          <img v-else src="/images/img_card.jpg" alt="img">          
                          </div>                        
                          <h3> {{service.title | truncate(100)}}</h3>
                          <b-card-text>
                              {{service.description | truncate(100)}}
                          </b-card-text>  
                          <a :href="`/servicio/${service.seo_url}`" class="btn btn-global btn-blank-pink">Ver más</a>                      
                        </b-card>  
                      </template>
                     <template v-if="service2 != null">
                      <b-card  v-for="service in service2.slice(0,maxShow2)" :key="service.id" v-show="tab.id == service.type"  class="card-styling three-columns-service">                            
                        <div class="hardcode-img-card" >
                        <img v-if="service.image" :src="service.image" alt="img">
                        <video-player class="videoCard" v-else-if="service.video" :srcVideo="service.video.file"></video-player>
                        
                        <img v-else src="/images/img_card.jpg" alt="img">          
                        </div>                        
                        <h3> {{service.title | truncate(100)}}</h3>
                        <b-card-text>
                            {{service.description | truncate(100)}}
                        </b-card-text>  
                        <a :href="`/servicio/${service.seo_url}`" class="btn btn-global btn-blank-pink">Ver más</a>                      
                      </b-card>  
                     </template>
                   <template v-if="service3 != null">
                      <b-card  v-for="service in service3.slice(0,maxShow3)" :key="service.id" v-show="tab.id == service.type"  class="card-styling three-columns-service">                                                   
                        <div class="hardcode-img-card" >
                        <img v-if="service.image" :src="service.image" alt="img">
                        <video-player class="videoCard" v-else-if="service.video" :srcVideo="service.video.file"></video-player>
                        
                        <img v-else src="/images/img_card.jpg" alt="img">          
                        </div>                        
                        <h3> {{service.title | truncate(100)}}</h3>
                        <b-card-text>
                            {{service.description | truncate(100)}}
                        </b-card-text>  
                        <a :href="`/servicio/${service.seo_url}`" class="btn btn-global btn-blank-pink">Ver más</a>                      
                      </b-card>  
                   </template>
                    <template v-if="service4 != null">
                      <b-card  v-for="service in service4.slice(0,maxShow4)" :key="service.id" v-show="tab.id == service.type"  class="card-styling three-columns-service">                            
                          <div class="hardcode-img-card" >
                          <img v-if="service.image" :src="service.image" alt="img">
                          <video-player class="videoCard" v-else-if="service.video" :srcVideo="service.video.file"></video-player>
                          
                          <img v-else src="/images/img_card.jpg" alt="img">          
                          </div>                        
                          <h3> {{service.title | truncate(100)}}</h3>
                          <b-card-text>
                              {{service.description | truncate(100)}}
                          </b-card-text>  
                          <a :href="`/servicio/${service.seo_url}`" class="btn btn-global btn-blank-pink">Ver más</a>                      
                      </b-card>
                    </template>
                     <template v-if="service5 != null">
                       <b-card v-for="service in service5.slice(0,maxShow5)" :key="service.id" v-show="tab.id == service.type"  class="card-styling three-columns-service">                            
                        <div class="hardcode-img-card" >
                        <img v-if="service.image" :src="service.image" alt="img">
                        <video-player class="videoCard" v-else-if="service.video" :srcVideo="service.video.file"></video-player>
                        
                        <img v-else src="/images/img_card.jpg" alt="img">          
                        </div>                        
                        <h3> {{service.title | truncate(100)}}</h3>
                        <b-card-text>
                            {{service.description | truncate(100)}}
                        </b-card-text>  
                        <a :href="`/servicio/${service.seo_url}`" class="btn btn-global btn-blank-pink">Ver más</a>                      
                    </b-card>  
                     </template>
                    <h2 class="title text-center pl-4 pr-4"  v-if="currentLengthService == 0">No hay servicios disponibles</h2>                                            
                                                                             
                </b-card-group>                                                                                                                          
                <div class="content-btn">          
                  <a @click.prevent="showMoreCard" v-if="tabIndex == 0" v-show="currentLengthService > maxShow1" class="center m-5 btn btn-global btn-pink"> Ver más </a>                   
                  <a @click.prevent="showMoreCard" v-else-if="tabIndex == 1" v-show="currentLengthService > maxShow2" class="center m-5 btn btn-global btn-pink"> Ver más </a>                   
                  <a @click.prevent="showMoreCard" v-else-if="tabIndex == 2" v-show="currentLengthService > maxShow3" class="center m-5 btn btn-global btn-pink"> Ver más </a>                   
                  <a @click.prevent="showMoreCard" v-else-if="tabIndex == 3" v-show="currentLengthService > maxShow4" class="center m-5 btn btn-global btn-pink"> Ver más </a>                   
                  <a @click.prevent="showMoreCard" v-else-if="tabIndex == 4" v-show="currentLengthService > maxShow5" class="center m-5 btn btn-global btn-pink"> Ver más </a>                   
                </div>
              </client-only>
            </b-tab>
            
        </b-tabs>
		<whatsapp v-if="otherPages[0].wsp_number && otherPages[0].show_wsp_number" :url="otherPages[0].wsp_number"></whatsapp>
      </div>           
  </div>


</template>

<script>
import NuxtSSRScreenSize from 'nuxt-ssr-screen-size'
import videoPlayer from '@/components/Globals/VideoPlayer'
import Whatsapp from '~/components/Globals/whatsapp.vue'
  export default {    
    mixins: [NuxtSSRScreenSize.NuxtSSRScreenSizeMixin], 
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
    components:{
		videoPlayer,
		Whatsapp
    },  
    created(){
        // this.preSelectSection(this.$route.hash)
        this.screenWidth = this.$vssWidth
        this.currentLengthCards(this.type[0].id)
    },
    data(){
        return{
            tabIndex:0,
            idCategory:0,
            maxShow1:6,
            maxShow2:6,
            maxShow3:6,
            maxShow4:6,
            maxShow5:6,
            totalShow:0,
            filtersubtheme:'',
            currentLengthService:null,
            BtnCardText:'Ver más',
            tabInfo:[
                {   
                    id:0,
                    title:'Tecnología',                    
                },
                {   
                    id:1,
                    title:'Seguridad',                    
                },
                {   
                    id:2,
                    title:'Facturación',                    
                },
                {   
                    id:3,
                    title:'Regulación',                    
                },
                {   
                    id:4,
                    title:'Otros',                    
                }                
            ],
            cardsInfo:[
                 {
                    "id": 1,
                    "only_text": [],
                    "gallery": [],
                    "image": [],
                    "video": [],
                    "text_image": [],
                    "text_video": [],
                    "image_text": [],
                    "video_text": [],
                    "title": "taerjita de prueba",
                    "relevant": null,
                    "register_date": "2021-01-20",
                    "type": "IMAGE",
                    "url": "",
                    "file": "http://localhost:8000/media/tips/file/img_card.jpg",
                    "text": "Integer diam tortor, gravida vitae lectus quis, vulputate auctor odio. Aenean sollicitudin est purus, at interdum nibh ...",
                    "is_active": "ACTIVE",
                    "theme": 2,
                    "sub_theme": 4
                },
                 {
                    "id": 2,
                    "only_text": [],
                    "gallery": [],
                    "image": [],
                    "video": [],
                    "text_image": [],
                    "text_video": [],
                    "image_text": [],
                    "video_text": [],
                    "title": "tarjeta de prueba",
                    "relevant": null,
                    "register_date": "2021-01-20",
                    "type": "IMAGE",
                    "url": "",
                    "file": "http://localhost:8000/media/tips/file/img_card.jpg",
                    "text": "Integer diam tortor, gravida vitae lectus quis, vulputate auctor odio. Aenean sollicitudin est purus, at interdum nibh ...",
                    "is_active": "ACTIVE",
                    "theme": 2,
                    "sub_theme": 4
                },
                 {
                    "id": 3,
                    "only_text": [],
                    "gallery": [],
                    "image": [],
                    "video": [],
                    "text_image": [],
                    "text_video": [],
                    "image_text": [],
                    "video_text": [],
                    "title": "card de prueba",
                    "relevant": null,
                    "register_date": "2021-01-20",
                    "type": "IMAGE",
                    "url": "",
                    "file": "http://localhost:8000/media/tips/file/img_card.jpg",
                    "text": "Integer diam tortor, gravida vitae lectus quis, vulputate auctor odio. Aenean sollicitudin est purus, at interdum nibh ...",
                    "is_active": "ACTIVE",
                    "theme": 2,
                    "sub_theme": 4
                },       
                {
                    "id": 4,
                    "only_text": [],
                    "gallery": [],
                    "image": [],
                    "video": [],
                    "text_image": [],
                    "text_video": [],
                    "image_text": [],
                    "video_text": [],
                    "title": "card de ",
                    "relevant": null,
                    "register_date": "2021-01-20",
                    "type": "IMAGE",
                    "url": "",
                    "file": "http://localhost:8000/media/tips/file/img_card.jpg",
                    "text": "Integer diam tortor, gravida vitae lectus quis, vulputate auctor odio. Aenean sollicitudin est purus, at interdum nibh ...",
                    "is_active": "ACTIVE",
                    "theme": 2,
                    "sub_theme": 4
                },                                                
            ],
            about:[],
            slickOptions: {
                dots: true,
                focusOnSelect: true,
                infinite: true,
                speed: 500,
                slidesToShow: 4,
                slidesToScroll: 2,
                touchThreshold: 5,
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
                            slidesToShow: 1,
                            slidesToScroll: 1,
                            centerMode: false,
                            arrows:false
                        }
                    }]
            },
            type:[],
            services:[],
            screenWidth:'',
            slickOptions: {
                dots: true,
                focusOnSelect: true,
                infinite: true,        
                adaptiveHeight:true,        
                speed: 500,        
                slidesToShow: 1,
                slidesToScroll: 1,                               
                responsive: [
                    {
                    breakpoint: 769,
                        settings: {
                            slidesToShow: 2,
                            slidesToScroll: 2,
                            infinite: true,
                            dots: true,                    
                        }
                    },          
                    {
                    breakpoint: 480,
                        settings: {
                            slidesToShow: 1,
                            slidesToScroll: 1,  
                            centerPadding:'50px'
                        }
                    }]
            },          
        }
    },    
    async asyncData({ $axios }) {
            const seos = await $axios.$get(`/seo/`)
            const seo  = seos.filter((seo) => seo.origin == 'SERVICE')
            const type = await $axios.$get(`/type/`) 
            const services = await $axios.$get(`/service/`)  
            const otherPages = await $axios.$get(`/other-pages/`)   
            var service1,service2,service3,service4,service5;
            
            if(type[0] != null){
              var service1 = services.filter(serv => serv.type == type[0].id)              
            }   
            if(type[1] != null){
              var service2 = services.filter(serv => serv.type == type[1].id)              
            }
            if(type[2] != null){
              var service3 = services.filter(serv => serv.type == type[2].id)              
            }
            if(type[3] != null){
              var service4 = services.filter(serv => serv.type == type[3].id)   
            }
              if(type[4] != null){
              var service5 = services.filter(serv => serv.type == type[4].id)   
            }
            
                
        return { type,services,seo,service1,service2,service3,service4, otherPages }
    },  
    methods:{
      preSelectSection(hash){
          if(hash.includes(this.union.seo_title)){              
              this.tabIndex = 0
          }
        },
        linkTab(idx) {
            if (this.tabIndex === idx) {
            return ['bg-primary', 'text-light']
            } else {
            return ['bg-light', 'text-info']
            }
        },
        currentLengthCards(id){
          const qty = this.services.filter(serv => serv.type == id)  
          this.currentLengthService = qty.length   
          this.idCategory = id               
        },
        showMoreCard(){            
            var currentLength = this.currentLengthService            
            var compare = currentLength - 3
            if(Math.sign(compare) == -1){
                console.log('es negativo')
            }else{
                if(compare.length >= 3){                    
                    this.maxShow1 = this.maxShow1 + 3
                    this.maxShow2 = this.maxShow2 + 3
                    this.maxShow3 = this.maxShow3 + 3
                    this.maxShow4 = this.maxShow4 + 3
                    this.maxShow5 = this.maxShow5 + 3                    
                }else{                    
                    this.maxShow1 = this.maxShow1 + compare
                    this.maxShow2 = this.maxShow2 + compare
                    this.maxShow3 = this.maxShow3 + compare
                    this.maxShow4 = this.maxShow4 + compare
                    this.maxShow5 = this.maxShow5 + compare
                    this.BtnCardText = ''                 
                }
            }
        }        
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
    }
 

}
</script>

<style lang="scss" scoped>

.card-deck{
  justify-content: center;
}

  .card{ 
    &.card-styling{
      -webkit-border-radius: 10px;
      -webkit-border-top-left-radius: 60px;
      -webkit-border-bottom-right-radius: 60px;
      border-radius: 10px!important;
      border-top-left-radius: 60px!important;
      border-bottom-right-radius: 60px!important;
      overflow: hidden;
      max-width: 35%;
      justify-content: center;
      @media screen and (min-width:601px) and (max-width:769px){
        max-width:60%;
      }
      @media screen and (max-width:600px){
        max-width:100%;
         border-top-left-radius: 40px!important;
        border-bottom-right-radius: 40px!important;
      }
      &.three-columns-service{
        flex: 1 1 auto;
        flex-direction: column;
        max-width: 30%;
        margin: 10px 13px;
        min-height: 480px;
        border:0;
        -webkit-box-shadow: 0px 0px 17px -3px #eeeeee;
        -moz-box-shadow: 0px 0px 17px -3px #eeeeee;
        box-shadow: 0px 0px 17px -3px #eeeeee;
        transition: .3s all;
        &:hover{
          -webkit-box-shadow: 0px 0px 17px 5px #eeeeee;
          -moz-box-shadow: 0px 0px 17px 5px #eeeeee;
          box-shadow: 0px 0px 17px 5px #eeeeee;
        }
        @media screen and (min-width:800px) and (max-width:900px) and (orientation:landscape){
          max-width:45%!important;
        }
        @media screen and (min-width:600px) and (max-width:900px) and (orientation:landscape){
          max-width:45%;
        }
        @media screen and (max-width: 768px)and (orientation:portrait){
          max-width: 45%;
          min-height: auto;
        }
          @media screen and (max-width: 760px){
          max-width: 100%;
          min-height: auto;
        }
      }
      &.slick-cards{
        max-width: 100%;          
        margin: auto;
        min-height: 340px;
        border:0;
        -webkit-box-shadow: 0px 0px 17px -3px #eeeeee;
        -moz-box-shadow: 0px 0px 17px -3px #eeeeee;
        box-shadow: 0px 0px 17px -3px #eeeeee;
        transition: .3s all;
        &:hover{
          -webkit-box-shadow: 0px 0px 17px 5px #eeeeee;
          -moz-box-shadow: 0px 0px 17px 5px #eeeeee;
          box-shadow: 0px 0px 17px 5px #eeeeee;
        }
      }
       h3{
          color: #001D85;
          font-size: 1.4rem;
          @media screen and (max-width:600px) {
            font-size: 1rem;;
          }
        }
        p{
          color:#001D85;
          @media screen and (max-width:600px) {
            font-size: .8rem;
          }
        }
      .hardcode-img-card{
        position: relative;
      
        img{
          position: relative;
          top: -20px;
          left: -20px;
          width: 115%;
          max-height: 190px; 
          height: 210px;         
          @media screen and (max-width:768px) {
            width:125%;
            max-height: 190px;
          }
        }      
        .date{
          position:absolute;
          bottom:15px;
          right:-20px;
          padding:5px 10px;
          color:#001D85;
          background-color: white;
          pointer-events: none;
        }     
      }
    }  
  }
  .loadMoreVersion{
    .card{
      max-width: 100%!important;
    }
  }
  .slick-slide{
    @media screen and (min-width:601px) and (max-width:769px){
      padding:10px;
    }
  }
  .services-tabs{
    padding-bottom: 10%!important;    
    @media screen and (min-width:500px) and (max-width:900px) and (orientation:landscape){
      .card-group{
        justify-content: center;
      }
    }
  }

  .empty-service{
      padding-bottom: 10%!important;
      @media screen and (min-width:1600px){
        padding-bottom: 0%!important;
      }
      @media screen and (min-width:767px) and (max-width:769px) and (orientation:portrait){
        padding-bottom: 26%!important;
      }
  }

  .content-btn{
    width:100%;
    position: relative;
    margin: auto;
    text-align: center;
  }
  .title-service{
    @media screen and (min-width:500px) and (max-width:800px) and (orientation:landscape){
      padding:0;
    }
  }

</style>