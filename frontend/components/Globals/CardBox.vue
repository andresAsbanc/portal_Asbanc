<template>
  <div>
    <b-card-group v-if="screenWidth > 768" class="row pb-1">
      <b-card v-for="data in datas.slice(0,currentPage + maxPerPage)" :key="data.id"   class="card-styling three-columns">      
        <div class="hardcode-img-card" >
          <!-- <img :src="data.file" alt="img"> -->
          <div  v-if="data.type == 'IMAGE'" class="img-card" :style="`background-image:url(${data.file})`"></div>
          <div  v-else-if="data.horizontal_image != null" class="img-card" :style="`background-image:url(${data.horizontal_image})`"></div>
          <video-player class="videoCard" v-else-if="data.type == 'VIDEO'" :srcVideo="data.file"></video-player>
          <iframe controls="0" v-else-if="data.type == 'URL'  && data.url != ''"  class="videoCard" width="420" height="250"
          :src="data.url+'?controls=0&showinfo=1&rel=0&modestbranding=0'">
          </iframe>
          <img v-else src="/images/img_card.jpg" alt="img">

          <small :class="data.type == 'VIDEO' ? 'date-video':''" class="date">{{ $moment(data.register_date).format('DD/MM/YY') }}</small>
        </div>
        <h3>{{data.title | truncate(120)}}</h3>
        <b-card-text v-if="bankreport">
          <span v-html="$options.filters.truncate(data.sub_title,120)"></span>
        </b-card-text>
        <b-card-text v-else>
          <div v-if="data.text">
            {{data.text | truncate(120)}}
          </div>
           <div v-else-if="data.resumen">
            {{data.resumen | truncate(120)}}
          </div>
           <div v-else-if="data.description">
            {{data.description | truncate(120)}}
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
    <b-card-group v-else-if="screenWidth <= 768 && loadMoreData" class="row" :class="loadMoreData ? 'loadMoreVersion':''">
      <b-card v-for="data in datas.slice(0,currentPage + maxPerPage)" :key="data.id"   class="card-styling three-columns">      
        <div class="hardcode-img-card" >
          <!-- <img v-if="data.type == 'IMAGE'" :src="data.file" alt="img"> -->
          <div  v-if="data.type == 'IMAGE'" class="img-card" :style="`background-image:url(${data.file})`"></div>
          <div  v-else-if="data.horizontal_image != null" class="img-card" :style="`background-image:url(${data.horizontal_image})`"></div>
          <video-player class="videoCard" v-else-if="data.type == 'VIDEO'" :srcVideo="data.file"></video-player>
          <iframe controls="0" v-else-if="data.type == 'URL'  && data.url != ''"  class="videoCard" width="420" height="250"
          :src="data.url+'?controls=0&showinfo=1&rel=0&modestbranding=0'">
          </iframe>
          <img v-else src="/images/img_card.jpg" alt="img">

          <small :class="data.type == 'VIDEO' ? 'date-video':''" class="date">{{ $moment(data.register_date).format('DD/MM/YY') }}</small>
        </div>
        <h3>{{data.title | truncate(120)}}</h3>
       <b-card-text v-if="bankreport">
          <span v-html="$options.filters.truncate(data.sub_title,120)"></span>
        </b-card-text>
             <b-card-text v-else>
           <div v-if="data.text">
            {{data.text | truncate(120)}}
          </div>
           <div v-else-if="data.resumen">
            {{data.resumen | truncate(120)}}
          </div>
           <div v-else-if="data.description">
            {{data.description | truncate(120)}}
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
      <VueSlickCarousel v-else class="pt-4 mb-4" v-bind="slickOptions">                            
       <b-card v-for="data in datas.slice(0,currentPage + maxPerPage)" :key="data.id"   class="card-styling slick-cards">      
        <div class="hardcode-img-card" >
          <!-- <img v-if="data.type == 'IMAGE'" :src="data.file" alt="img"> -->
          <div  v-if="data.type == 'IMAGE'" class="img-card" :style="`background-image:url(${data.file})`"></div>
          <div  v-else-if="data.horizontal_image != null" class="img-card" :style="`background-image:url(${data.horizontal_image})`"></div>
          <video-player class="videoCard" v-else-if="data.type == 'VIDEO'" :srcVideo="data.file"></video-player>
          <iframe controls="0" v-else-if="data.type == 'URL'  && data.url != ''"  class="videoCard" width="420" height="250"
          :src="data.url+'?controls=0&showinfo=1&rel=0&modestbranding=0'">
          </iframe>
          <img v-else src="/images/img_card.jpg" alt="img">

          <small :class="data.type == 'VIDEO' ? 'date-video':''" class="date">{{ $moment(data.register_date).format('DD/MM/YY') }}</small>
        </div>
        <h3>{{data.title | truncate(120)}}</h3>
        <b-card-text v-if="bankreport">
          <span v-html="$options.filters.truncate(data.sub_title,120)"></span>
        </b-card-text>
        <b-card-text v-else>
          <div v-if="data.text">
            {{data.text | truncate(120)}}
          </div>
           <div v-else-if="data.resumen">
            {{data.resumen | truncate(120)}}
          </div>
           <div v-else-if="data.description">
            {{data.description | truncate(120)}}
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
    <a :href="globalBtnUrl" v-show="currentPage + maxPerPage < datas.length" @click.prevent="showMoreData" class="center-btn m-5 btn btn-global" :class="btnStyle != null ? `btn-${globalBtnStyle}`:''">Ver más</a>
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
    yearSelected:Number,
    monthSelected:Number,
    stillLoading:Boolean
  },
  data(){
    return{
      screenWidth:'',
      showReadMore: true,    
      currentPage: 1,
      maxPerPage: 5,
      items: [],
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
            breakpoint: 700,
                settings: {
                    slidesToShow: 1,
                    slidesToScroll: 1,  
                    centerPadding:'50px'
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
    this.items = this.datas
    if(this.limitCard != ''){
      this.maxPerPage = this.limitCard
    }
  },
  methods:{
    checkData(data){
      if(this.subtheme != ''){
        return parseInt(this.subtheme) == data.sub_theme
      }else{
        return true
      }
    },
    showMoreData(){
        this.currentPage += 3;
        this.$emit('showMore')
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
    paginatedData() {
      var vm = this;
      var yearSelected = vm.yearSelected;
      var monthSelected = vm.monthSelected;
      var items = vm.items          
      if(yearSelected && !monthSelected){        
        return items.filter(function() {					          
            for(var y in items){                                            
                if(parseInt(items[y].register_date.split('-')[0]) == yearSelected){                    
                    return vm.items.slice(0, vm.currentPage * vm.maxPerPage);                    
                }            
            }

				});
      }else if(!yearSelected && monthSelected){        
        return items.filter(function() {
            for(var y in items){
              if(parseInt(items[y].register_date.split('-')[1]) == monthSelected){
                  return vm.items.slice(0, vm.currentPage * vm.maxPerPage);
              }            
            }

				});
      }else if(yearSelected && monthSelected){
        return items.filter(function() {
            for(var y in items){
              if(parseInt(items[y].register_date.split('-')[0]) == yearSelected && parseInt(items[y].register_date.split('-')[1]) == monthSelected){
                  return items.slice(0, vm.currentPage * vm.maxPerPage);
              }            
            }
				});
      }else{
        return this.items.slice(0, this.currentPage * this.maxPerPage);
      }
    }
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
      border-radius: 5px!important;
      border-top-left-radius: 60px!important;
      border-bottom-right-radius: 60px!important;
      overflow: hidden;
      max-width: 35%;
      justify-content: center;
      // -webkit-box-shadow: 0px 0px 17px -3px #b8b8b833;
      // -moz-box-shadow: 0px 0px 17px -3px #b8b8b833;
      box-shadow: 0px 0px 17px -3px #eeeeee;
      border: 0;
      transition: .3s all;
       &.hover-card{
        cursor: pointer;
      }
      &.event-webinar-card{  
        @media screen and (min-width:901px){
          max-width:40%;
        }      
          @media screen and (min-width:500px) and (max-width:900px){
            max-width: 45%;
          }      
        @media screen and (min-width:500px) and (max-width:700px){
          max-width:45%;
        }
        .hardcode-img-card{
          img{
            @media screen and (min-width:600px){
              min-height:220px;
              max-height: 240px;
            }
            @media screen and (min-width:600px) and (max-width:769px){
              min-height:150px;
            }
          
          }
        }
        .btn{
          @media screen and (min-width:600px) and (max-width:900px) and (orientation:landscape){
            margin-bottom: 0px!important;
          }
        }
      }
      &:hover{
        @media screen and (min-width:1100px){
          -webkit-box-shadow: 0px 0px 17px 5px #b8b8b833;
          -moz-box-shadow: 0px 0px 17px 5px #b8b8b833;
          box-shadow: 0px 0px 17px 5px #b8b8b833;
        }
        }
      @media screen and (min-width:601px) and (max-width:769px){
        max-width:60%;
      }
      @media screen and (max-width:600px){
        max-width:100%;
         border-top-left-radius: 40px!important;
        border-bottom-right-radius: 40px!important;
      }
      &.two-columns-one-mobile{
        flex: 1 1 auto;
        flex-direction: column;
        max-width: 45%;
        margin: 20px 13px;
        min-height: 430px;
        border:0;
        -webkit-box-shadow: 0px 0px 17px -3px #b8b8b833;
        -moz-box-shadow: 0px 0px 17px -3px #b8b8b833;
        box-shadow: 0px 0px 17px -3px #b8b8b833;
        transition: .3s all;
        .hardcode-img-card{
          img{
            min-height: 220px;
          }        
          .img-card{
            background-position: center;
            background-size: cover;
            display:block;
            width: 120%;
            position:relative;
            top: -20px;
            left: -20px;            
            max-height: 210px;
            min-height: 170px;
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
          -webkit-box-shadow: 0px 0px 17px 5px #b8b8b833;
          -moz-box-shadow: 0px 0px 17px 5px #b8b8b833;
          box-shadow: 0px 0px 17px 5px #b8b8b833;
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
        -webkit-box-shadow: 0px 0px 17px -3px #b8b8b833;
        -moz-box-shadow: 0px 0px 17px -3px #b8b8b833;
        box-shadow: 0px 0px 17px -3px #b8b8b833;
        transition: .3s all;
        .hardcode-img-card{
          img{
            min-height: 265px;
            @media screen and (max-width: 1024px){
              min-height: 150px;
            }
          }
          .img-card{
            background-position: center;
            background-size: cover;
            display:block;            
            position:relative;
            top: -20px;
            left: -20px;
            width: 120%;
            max-height: 210px;
            min-height: 170px;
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
          -webkit-box-shadow: 0px 0px 17px 5px #b8b8b833;
          -moz-box-shadow: 0px 0px 17px 5px #b8b8b833;
          box-shadow: 0px 0px 17px 5px #b8b8b833;
          }
        }
        @media screen and (max-width: 768px){
          max-width: 46%;
          min-height: auto;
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
        -webkit-box-shadow: 0px 0px 17px -3px #b8b8b833;
        -moz-box-shadow: 0px 0px 17px -3px #b8b8b833;
        box-shadow: 0px 0px 17px -3px #b8b8b833;
        transition: .3s all;
        &:hover{
          @media screen and (min-width:1100px){
          -webkit-box-shadow: 0px 0px 17px 5px #b8b8b833;
          -moz-box-shadow: 0px 0px 17px 5px #b8b8b833;
          box-shadow: 0px 0px 17px 5px #b8b8b833;
          }
        }
        @media screen and (max-width: 893px) and (orientation:landscape){
          width:100%;
          max-width: 360px;
        }
        @media screen and (max-width: 768px){
          max-width: 46%;
          min-height: auto;
        }
      }
      &.slick-cards{
        max-width: 100%;          
        margin: auto;
        min-height: 340px;
        border:0;
        -webkit-box-shadow: 0px 0px 17px -3px #b8b8b833;
        -moz-box-shadow: 0px 0px 17px -3px #b8b8b833;
        box-shadow: 0px 0px 17px -3px #b8b8b833;
        transition: .3s all;
        &:hover{
          @media screen and (min-width:1100px){
          -webkit-box-shadow: 0px 0px 17px 5px #b8b8b833;
          -moz-box-shadow: 0px 0px 17px 5px #b8b8b833;
          box-shadow: 0px 0px 17px 5px #b8b8b833;
          }
        }
      }
       h3{
          color: #001D85;
          font-size: 1.4rem;
          @media screen and (min-width:600px) and (max-width:769px){
            font-size: 1.15rem;
          }
          @media screen and (max-width:600px) {
            font-size: 1rem;;
          }
        }
        p{
          color:#001D85;
          @media screen and (min-width:600px) and (max-width:769px){
            font-size: .9rem;
            line-height: 20px;
          }
          @media screen and (max-width:600px) {
            font-size: .8rem;
            padding-bottom:7px;
          }
        }
      .hardcode-img-card{
        position: relative;
      
        img{
          position: relative;
          top: -20px;
          left: -20px;
          width: 120%;
          max-height: 210px;      
          min-height:170px;    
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
            width: 116.5%;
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
          &.date-video{
            bottom:28px;
            right:-22px;
          }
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
</style>