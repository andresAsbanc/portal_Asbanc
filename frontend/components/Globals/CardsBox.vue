<template>
  <div>
    <b-card-group v-if="screenWidth > 800" class="row pb-1">
      <b-card v-for="data in datas.slice(0,limitCard)" :key="data.id"  v-show="checkData(data)" :style="data.my_order != undefined ? `order:${data.my_order}`:''" class="card-styling three-columns">          
        <div class="hardcode-img-card">          
          <div  v-if="data.type == 'IMAGE'" class="img-card" :style="`background-image:url(${data.file})`"></div>
          <video-player class="videoCard" v-else-if="data.type == 'VIDEO'" :srcVideo="data.file"></video-player>
          <iframe controls="0" v-else-if="data.type == 'URL'  && data.url != ''"  class="videoCard" width="420" height="250"
          :src="data.url+'?controls=0&showinfo=1&rel=0&modestbranding=0'">
          </iframe>
          <img v-else :src="data.horizontal_image" alt="img">

          <small :class="data.type == 'VIDEO' ? 'date-video':''" class="date">{{ $moment(data.register_date).format('DD/MM/YY') }}</small>
        </div>
        <h3>{{data.title | truncate(120)}}</h3>
        <b-card-text v-if="bankreport">
          <span v-for="textdata in data.text_content_first" :key="textdata.id" v-html="$options.filters.truncate(textdata.text,100)"></span>
        </b-card-text>
        <b-card-text v-else>
          <div v-if="data.text">
            {{data.text | truncate(120)}}
          </div>
           <div v-else-if="data.resumen">
            {{data.resumen | truncate(120)}}
          </div>
          <div v-else>
            {{data.resume | truncate(120)}}
          </div>
        </b-card-text>
        <template v-if="urlIntern">
          <NuxtLink :to="`/${urlIntern}/${data.seo_url}`" class="btn btn-global" :class="btnStyle != null ? `btn-${btnStyle}`:''">{{ btnText }}</NuxtLink>
        </template>
        
        <template v-else>
          <a href="#" class="btn btn-global" :class="btnStyle != null ? `btn-${btnStyle}`:''">{{ btnText }}</a>
        </template>
      </b-card>     
    </b-card-group>
    <no-ssr v-else-if="screenWidth > 769 && screenWidth < 800 && loadMoreData">
      <div v-if="stillLoading" class="d-flex justify-content-center m-5">
        <b-spinner variant="primary" label="Spinning"></b-spinner>
      </div>
      <VueSlickCarousel v-else class="pt-4 mb-4" :class="colorDots ? colorDots:''" v-bind="slickOptions">                            
        <b-card v-for="data in datas.slice(0,limitCard)" :key="data.id"  v-show="checkData(data)" class="card-styling slick-cards">      
          <div class="hardcode-img-card" >          
            <div  v-if="data.type == 'IMAGE'" class="img-card" :style="`background-image:url(${data.file})`"></div>
            <video-player class="videoCard" v-else-if="data.type == 'VIDEO'" :srcVideo="data.file"></video-player>
            <iframe controls="0" v-else-if="data.type == 'URL'  && data.url != ''"  class="videoCard" width="420" height="250"
            :src="data.url+'?controls=0&showinfo=1&rel=0&modestbranding=0'">
            </iframe>
            <img v-else :src="data.horizontal_image" alt="img">

            <small :class="data.type == 'VIDEO' ? 'date-video':''" class="date">{{ $moment(data.register_date).format('DD/MM/YY') }}</small>
          </div>
          <h3>{{data.title | truncate(120)}}</h3>
          <b-card-text v-if="bankreport">
            {{data.text_content.text | truncate(120)}}
          </b-card-text>
          <b-card-text v-else>
            <div v-if="data.text">
            {{data.text | truncate(120)}}
          </div>
           <div v-else-if="data.resumen">
            {{data.resumen | truncate(120)}}
          </div>
          <div v-else>
            {{data.resume | truncate(120)}}
          </div>
          </b-card-text>
          <template v-if="urlIntern">
            <NuxtLink :to="`/${urlIntern}/${data.id}`" class="btn btn-global" :class="btnStyle != null ? `btn-${btnStyle}`:''">{{ btnText }}</NuxtLink>
          </template>
          
          <template v-else>
            <a href="#" class="btn btn-global" :class="btnStyle != null ? `btn-${btnStyle}`:''">{{ btnText }}</a>
          </template>
        </b-card>                          
      </VueSlickCarousel> 
    </no-ssr>
    <b-card-group v-else-if="screenWidth <= 769 && loadMoreData" class="row" :class="loadMoreData ? 'loadMoreVersion':''">
      <b-card v-for="data in datas.slice(0,limitCard)" :key="data.id"  v-show="checkData(data)" class="card-styling three-columns">      
        <div class="hardcode-img-card" >          
          <div  v-if="data.type == 'IMAGE'" class="img-card" :style="`background-image:url(${data.file})`"></div>
          <video-player class="videoCard" v-else-if="data.type == 'VIDEO'" :srcVideo="data.file"></video-player>
          <iframe controls="0" v-else-if="data.type == 'URL'  && data.url != ''"  class="videoCard" width="420" height="250"
          :src="data.url+'?controls=0&showinfo=1&rel=0&modestbranding=0'">
          </iframe>
          <img v-else :src="data.horizontal_image" alt="img">

          <small :class="data.type == 'VIDEO' ? 'date-video':''" class="date">{{ $moment(data.register_date).format('DD/MM/YY') }}</small>
        </div>
        <h3>{{data.title | truncate(120)}}</h3>
        <b-card-text v-if="bankreport">
          {{data.text_content_first.text | truncate(120)}}
        </b-card-text>
        <b-card-text v-else>
          <div v-if="data.text">
            {{data.text | truncate(120)}}
          </div>
           <div v-else-if="data.resumen">
            {{data.resumen | truncate(120)}}
          </div>
          <div v-else>
            {{data.resume | truncate(120)}}
          </div>
        </b-card-text>
        <template v-if="urlIntern">
          <NuxtLink :to="`/${urlIntern}/${data.seo_url}`" class="btn btn-global" :class="btnStyle != null ? `btn-${btnStyle}`:''">{{ btnText }}</NuxtLink>
        </template>
        
        <template v-else>
          <a href="#" class="btn btn-global" :class="btnStyle != null ? `btn-${btnStyle}`:''">{{ btnText }}</a>
        </template>
      </b-card>     
    </b-card-group>

    <no-ssr v-else>
      <div v-if="stillLoading" class="d-flex justify-content-center m-5">
        <b-spinner variant="primary" label="Spinning"></b-spinner>
      </div>
      <VueSlickCarousel v-else class="pt-4 mb-4" :class="colorDots ? colorDots:''" v-bind="slickOptions">                            
        <b-card v-for="data in datas.slice(0,limitCard)" :key="data.id"  v-show="checkData(data)" class="card-styling slick-cards">      
          <div class="hardcode-img-card" >          
            <div  v-if="data.type == 'IMAGE'" class="img-card" :style="`background-image:url(${data.file})`"></div>
            <video-player class="videoCard" v-else-if="data.type == 'VIDEO'" :srcVideo="data.file"></video-player>
            <iframe controls="0" v-else-if="data.type == 'URL'  && data.url != ''"  class="videoCard" width="420" height="250"
            :src="data.url+'?controls=0&showinfo=1&rel=0&modestbranding=0'">
            </iframe>
            <img v-else :src="data.horizontal_image" alt="img">

            <small :class="data.type == 'VIDEO' ? 'date-video':''" class="date">{{ $moment(data.register_date).format('DD/MM/YY') }}</small>
          </div>
          <h3>{{data.title | truncate(120)}}</h3>
          <b-card-text v-if="bankreport">
            {{data.text_content.text | truncate(120)}}
          </b-card-text>
          <b-card-text v-else>
            <div v-if="data.text">
            {{data.text | truncate(120)}}
          </div>
           <div v-else-if="data.resumen">
            {{data.resumen | truncate(120)}}
          </div>
          <div v-else>
            {{data.resume | truncate(120)}}
          </div>
          </b-card-text>
          <template v-if="urlIntern">
            <NuxtLink :to="`/${urlIntern}/${data.id}`" class="btn btn-global" :class="btnStyle != null ? `btn-${btnStyle}`:''">{{ btnText }}</NuxtLink>
          </template>
          
          <template v-else>
            <a href="#" class="btn btn-global" :class="btnStyle != null ? `btn-${btnStyle}`:''">{{ btnText }}</a>
          </template>
        </b-card>                          
      </VueSlickCarousel> 
    </no-ssr>

       
    <a :href="globalBtnUrl" v-show="globalBtnText && limitCard < datas.length" @click.prevent="showMoreData" class="center-btn m-5 btn btn-global" :class="btnStyle != null ? `btn-${globalBtnStyle}`:''">{{ globalBtnText }}</a>
  </div>
</template>

<script>
import NuxtSSRScreenSize from 'nuxt-ssr-screen-size'
import videoPlayer from '@/components/Globals/VideoPlayer'
export default {
  mixins: [NuxtSSRScreenSize.NuxtSSRScreenSizeMixin],
  props:{
    btnStyle:String,
    btnText:String,
    colorDots:String,
    date:Boolean,
    globalBtnUrl:String,
    globalBtnText:String,
    globalBtnStyle:String,
    datas:Array,
    subtheme:String,
    limitCard:Number,
    loadMoreData:Boolean,
    bankreport:Boolean,
    urlIntern:String,
    currentPage: Number,
    maxPerPage: Number,
    showReadMore: Boolean,    
  },
  data(){
    return{
      screenWidth:'',
      stillLoading:true,
      screenMode:'',
      slickOptions: {
        dots: true,
        focusOnSelect: true,
        infinite: true,        
        adaptiveHeight:true,        
        speed: 500,        
        slidesToShow: 1,
        slidesToScroll: 1,  
        cssEase: 'linear', 
        arrows:false,                            
        responsive: [
           {
            breakpoint: 1025,
                settings: {
                    slidesToShow: 2,
                    slidesToScroll: 2,
                    infinite:false                      
                }
            },     
           {
            breakpoint: 900,
                settings: {
                    slidesToShow: 1,
                    slidesToScroll: 1,
                    infinite:false                      
                }
            },        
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
            breakpoint: 700,
                settings: {
                    slidesToShow: 1,
                    slidesToScroll: 1,  
                    centerPadding:'50px',
                    infinite:false
                }
            }]
      },
    }
  },
  components:{
    videoPlayer
  },  
  created(){
    this.screenWidth = this.$vssWidth
  },
  mounted(){
    setTimeout(() => {
      this.stillLoading = false
    }, 500);
  },
  methods:{
    checkData(data){
      if(this.subtheme != ''){
        return parseInt(this.subtheme) == data.sub_theme
      }else{
        return true
      }
    },
     handleOrientationChange() {
      const orientation = window.screen.orientation.type
      if (orientation === "portrait") {
        this.screenMode = orientation
      } else if (orientation === "landscape") {
        this.screenMode = orientation
      }
    },
    showMoreData(){
      this.$emit('showMore')
    },
    loadMore() {
      this.currentPage += 1;
    },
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
  computed: {
    totalResults() {
      return Object.keys(this.data).length;
    },
    pageCount() {
      return Math.ceil(this.totalResults / this.maxPerPage);
    },

    paginatedData() {
      return this.data.slice(0, this.currentPage * this.maxPerPage);
    },
  },
}
</script>

<style lang="scss">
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
      -webkit-box-shadow: 0px 0px 17px -3px #b8b8b8;
      -moz-box-shadow: 0px 0px 17px -3px #b8b8b8;
      box-shadow: 0px 0px 17px -3px #b8b8b8;
      border: 0;
      transition: .3s all;
      overflow: hidden;
      -webkit-backface-visibility: hidden;
      -moz-backface-visibility: hidden;
      -webkit-transform: translate3d(0, 0, 0);
      -moz-transform: translate3d(0, 0, 0);            
      &:hover{
          @media screen and (min-width:1100px){
            -webkit-box-shadow: 0px 0px 17px 5px #b8b8b8;
            -moz-box-shadow: 0px 0px 17px 5px #b8b8b8;
            box-shadow: 0px 0px 17px 5px #b8b8b8;
          }
        }
      @media screen and (min-width:601px) and (max-width:769px){
        max-width:350px;
      }
      @media screen and (min-width:501px) and (max-width:900px) and (orientation:landscape){
        max-width: 360px!important;
        margin:auto;
        margin-bottom:20px;
      }
      @media screen and (max-width:500px){        
         border-top-left-radius: 40px!important;
        border-bottom-right-radius: 40px!important;
         max-width: 92%!important;
          margin-left:4%!important;
          min-height: 330px;
      }
      &.two-columns-one-mobile{
        flex: 1 1 auto;
        flex-direction: column;
        max-width: 45%;
        margin: 20px 13px;
        min-height: 430px;
        border:0;
        -webkit-box-shadow: 0px 0px 17px -3px #eeeeee;
        -moz-box-shadow: 0px 0px 17px -3px #eeeeee;
        box-shadow: 0px 0px 17px -3px #eeeeee;
        transition: .3s all;
        .hardcode-img-card{
          img{
            min-height: 220px;
          }        
          .img-card{
            background-position: center;
            background-size: cover;
            display:block;            
            position:relative;
            top: -20px;
            left: -20px;
            width: 115%;
            max-height: 210px;
            min-height: 185px;
            @media screen and (min-width: 1022px) and (max-width: 1025px) and (orientation:landscape){
              width:118%;
            }
            @media screen and (min-width: 767px) and (max-width: 769px) and (orientation:portrait){
              width:118%;
            }
            @media screen and (max-width: 320px){
              width: 118%;
            }
          }  
        }
        &:hover{
          @media screen and (min-width:1100px){
          -webkit-box-shadow: 0px 0px 17px 5px #eeeeee;
          -moz-box-shadow: 0px 0px 17px 5px #eeeeee;
          box-shadow: 0px 0px 17px 5px #eeeeee;
          }
        }
        @media screen and (max-width: 768px){
          max-width: 100%;
          min-height: auto;
          margin:20px 0px;
        }
      }
      &.two-columns{
        flex: 1 1 auto;
        flex-direction: column;
        max-width: 45%;
        margin: 20px 13px;
        min-height: 430px;
        border:0;
        -webkit-box-shadow: 0px 0px 17px -3px #eeeeee;
        -moz-box-shadow: 0px 0px 17px -3px #eeeeee;
        box-shadow: 0px 0px 17px -3px #eeeeee;
        transition: .3s all;
        .hardcode-img-card{          
          img{
            @media screen and (min-width:1025px){
              min-height: 265px;
              width:110%;
            }

          }

          .img-card{
            background-position: center;
            background-size: cover;
            display:block;            
            position:relative;
            top: -20px;
            left: -20px;
            width: 115%;
            max-height: 210px;
            min-height: 185px;
            @media screen and (min-width: 1022px) and (max-width: 1025px) and (orientation:landscape){
              width:118%;
            }
            @media screen and (min-width: 767px) and (max-width: 769px) and (orientation:portrait){
              width:118%;
            }
            @media screen and (max-width: 320px){
              width: 118%;
            }
          }  
        }
        &:hover{
          @media screen and (min-width:1100px){
          -webkit-box-shadow: 0px 0px 17px 5px #eeeeee;
          -moz-box-shadow: 0px 0px 17px 5px #eeeeee;
          box-shadow: 0px 0px 17px 5px #eeeeee;
          }
        }
        @media screen and (max-width: 768px){
          max-width: 46%;
          min-height: auto;
        }
        @media screen and (max-width: 420px){
          max-width:100%!important;
        }
      }
      &.three-columns{
        flex: 1 1 auto;
        flex-direction: column;
        max-width: 30%;
        width:100%;
        margin: 13px;
        min-height: 430px;
        border:0;
        -webkit-box-shadow: 0px 0px 17px -3px #00000026;
        -moz-box-shadow: 0px 0px 17px -3px #00000026;
        box-shadow: 0px 0px 17px -3px #00000026;
        transition: .3s all;
        &:hover{
          @media screen and (min-width:1100px){
          -webkit-box-shadow: 0px 0px 25px -4px rgb(0 0 0 / 25%);
          -moz-box-shadow: 0px 0px 25px -4px rgb(0 0 0 / 25%);
          box-shadow: 0px 0px 25px -4px rgb(0 0 0 / 25%);
          }
        }
        @media screen and (min-width: 560px)  and (max-width: 893px) and (orientation:landscape){
          max-width: 360px!important;
          margin:15px auto;
        }
        @media screen and (min-width: 760px) and (max-width: 768px) and (orientation:portrait){
          max-width: 45%!important;
          min-height: auto;
        }
        @media screen and (max-width: 768px){
          max-width: 46%;
          min-height: auto;
        }
        @media screen and (max-width: 320px){
          margin: 10px 8px;
        }
        .btn-global{
          @media screen and (min-width: 560px)  and (max-width: 893px) and (orientation:landscape){
            margin-bottom: 0px!important;
          }
        }
      }
      &.slick-cards{
        max-width: 100%;          
        margin: auto;
        min-height: 340px;
        border:0;
        -webkit-box-shadow: 0px 0px 17px -4px rgb(184 184 184 / 12%);
        -moz-box-shadow: 0px 0px 17px -4px rgb(184 184 184 / 12%);
        box-shadow: 0px 0px 17px -4px rgb(184 184 184 / 12%);
        transition: .3s all;    
        margin-bottom: 15px!important;
        &:hover{
          @media screen and (min-width:1100px){
          -webkit-box-shadow: 0px 0px 17px 5px #05050563;
          -moz-box-shadow: 0px 0px 17px 5px #05050563;
          box-shadow: 0px 0px 17px 5px #05050563!important;
          }
        }
      }
       h3{
          color: #001D85;
          font-size: 1.4rem;
          @media screen and (min-width:1023px) and (max-width:1025px) {
            font-size: 1.1rem;
          }
          @media screen and (max-width:600px) {
            font-size: 1rem;;
          }
        }
        p{
          color:#001D85;
          font-weight: 600;
          @media screen and (min-width:1023px) and (max-width:1025px) {
            font-size: .9rem;
            line-height: 19px;
          }
          @media screen and (max-width:600px) {
            font-size: .8rem;
          }
        }
      .hardcode-img-card{
        position: relative;
        width: 100%;
        img{
          position: relative;
          top: -20px;
          left: -20px;
          width: 115%;
          max-height: 210px;      
          min-height:185px;    
          @media screen and (max-width:768px) {
            width:125%;
            max-height: 240px;
          }
        }  
        .img-card{
            background-position: center;
            background-size: cover;
            display:block;            
            position:relative;
            top: -20px;
            left: -20px;
            width: 115%;
            max-height: 210px;
            min-height: 185px;
            @media screen and (min-width: 1022px) and (max-width: 1025px) and (orientation:landscape){
              width:118%;
            }
            @media screen and (min-width: 767px) and (max-width: 769px) and (orientation:portrait){
              width:118%;
            }
            @media screen and (max-width: 320px){
              width: 118%;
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
          font-family: 'Barlow';
          font-weight: 600;
          @media screen and (min-width: 570px) and (max-width: 900px) and (orientation:landscape){
            bottom: 15px;
            right: -20px;
          }
          @media screen and (min-width: 560px) and (max-width: 569px) and (orientation:landscape){
              right:-20px;
              bottom:15px;
          }
          &.date-big{
                right:9.5%;
                bottom:0;
                @media screen and (min-width:1022px) and (max-width:1025px) and (orientation:landscape){
                    right:8.5%;
                }
                @media screen and (min-width:767px) and (max-width:769px) and (orientation:portrait){
                    right:7.5%;
                }
                @media screen and (max-width:600px){
                    right:7.5%;
                }                
                @media screen and (max-width:320px){
                    right:6%;
                }
                @media screen and (min-width: 580px) and (max-width: 900px) and (orientation:landscape){
                  right:1.5%;
                }
                @media screen and (min-width: 560px) and (max-width: 580px) and (orientation:landscape){
                  right:9%;
                }
          }
        }     
      }
    }  
  }
  .loadMoreVersion{
    .card{
      max-width: 100%!important;
    }
    @media screen and (min-width: 560px) and (max-width: 900px) and (orientation:landscape){
      display:flex;
      justify-content: center;
      margin:auto;
    }
  }
  .slick-slide{
    @media screen and (min-width:601px) and (max-width:769px){
      padding:10px;
    }
  }
</style>