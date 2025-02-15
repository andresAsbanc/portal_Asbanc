<template>
  <div>
    <pre-load-skeleton v-if="loading" viewSection="home"></pre-load-skeleton>
    <!-- Novedades -->
    <div class="container pb-4">
      <Banners v-if="!loading" :slides="home.banners" class="banner_home" />
      <h1 v-if="!loading && home.news_report.length" class="title mt-sm-4">
        Novedades
      </h1>
      
      <CardsBox v-if="!loading && home.news_report.length" :limitCard="3" urlIntern="noticia" colorDots="pink" :datas="home.news_report" :date="true" :subtheme="''" class="mb-5 pl-1 pr-1 pl-sm-4 pr-sm-4 home-news"  btnStyle="blank-pink" btnText="Leer noticia"  globalBtnStyle="pink"  />        
      
      <div v-if="!loading && home.news_report.length" class="mx-auto text-center mb-1">
        <nuxt-link class="btn btn-global btn-pink" to="/prensa">Ver más</nuxt-link>
      </div>
    </div>
    <!-- reciente informe bancario -->
    <!-- Estilo: individual -->
    <section v-if="!loading && home.banking_report != null && home.banking_report2 == null" class="bank-informations mt-4">
      <div class="container pt-4 pl-3 pr-3 pl-sm-5 pr-sm-5">
          <h1 class="title pl-3 pr-3">
            Informes Bancarios
          </h1>
          <b-card no-body  class="overflow-hidden ml-sm-5 mr-sm-5">
            <b-row no-gutters>
              <b-col class="img-side"  md="12" lg="6">
                <b-card-img v-if="home.banking_report.type == 'IMAGE'" :src="home.banking_report.file" alt="Image"></b-card-img>                   
                <video-player class="videoCard homeVideo" v-else-if="home.banking_report.type == 'VIDEO'" :srcVideo="home.banking_report.file"></video-player>
                <iframe controls="0" v-else-if="home.banking_report.type == 'URL'  && home.banking_report.url != ''"  class="videoCard homeVideo" width="420" height="250"
                  :src="home.banking_report.url+'?controls=0&showinfo=1&rel=0&modestbranding=0'">
                </iframe>
                <b-card-img v-else src="/images/img_card.jpg" alt="img"></b-card-img> 
              </b-col>
              <b-col md="12" lg="6">
                <b-card-body class="pt-4 mt-3 pl-sm-5" :title="home.banking_report.title">
                  <b-card-text  v-html="$options.filters.truncate(home.banking_report.sub_title,130)">                    
                  </b-card-text>
                  <nuxt-link :to="'/estadistica-del-sector/'+home.banking_report.seo_url" class="btn btn-global btn-home-horizontal btn-blank-celeste">Leer informe</nuxt-link>
                </b-card-body>
              </b-col>
            </b-row>
          </b-card>
          <div  v-if="!loading" class="mx-auto text-center pb-4">
            <nuxt-link class="btn btn-global btn-blue mt-5 mb-4 mx-auto" to="/estadisticas-del-sector">Ver más</nuxt-link>
          </div>
      </div>
    </section>
    <section v-if="!loading && home.banking_report != null && home.banking_report2 != null" class="bank-informations mt-4">
      <div class="container pt-4 pl-3 pr-3 pl-sm-5 pr-sm-5">
          <h1 class="title pl-3 pr-3">
            Informes Bancarios
          </h1>
          <CardsBox v-if="!loading && home.bank_report.length" :limitCard="3" urlIntern="estadistica-del-sector" colorDots="pink" :datas="home.bank_report" :date="true" :subtheme="''" class="mb-5 pl-1 pr-1 pl-sm-4 pr-sm-4 home-news"  btnStyle="blank-pink" btnText="Leer noticia"  globalBtnStyle="pink"  />        
          <div  v-if="!loading" class="mx-auto text-center pb-4">
            <nuxt-link class="btn btn-global btn-blue mt-5 mb-4 mx-auto" to="/estadisticas-del-sector">Ver más</nuxt-link>
          </div>
      </div>
    </section>
    <section v-if="!loading && home.label_events1 && home.event_document_one_event.title || !loading && home.label_events1 && home.event_document_two_event.title" class="events-webinars" style="background-image:url('/images/abstract-logo-bg.svg')">
      <div class="container p-3 p-sm-1 p-lg-5 pb-5 pb-sm-1">
        <h5 class="subtitle text-center">{{home.label_events1}}</h5>
        <h1 class="title t-barlow-bold">{{home.label_events2}}</h1>
        <b-card-group deck>        
              <b-card class="card-styling event-webinar-card mr-sm-4" :class="home.type_one == 'WEBINAR' ? 'webinar':'event'" v-if="home.event_document_one_event && home.event_document_one_event.register_date">
                <div class="hardcode-img-card" >
                  <img :src="home.event_document_one_event.main_image" alt="img">
                  <small class="date">{{$moment(home.event_document_one_event.register_date).format('DD/MM/YY')}}</small>
                </div>
                <!-- <h3>{{home.event_document_one_event.title}}</h3> -->
                <h3 v-if="home.type_one == 'WEBINAR'">{{otherPages[0].webinar_label}}</h3>
                <h3 v-else>{{otherPages[0].event_label}}</h3>
                <b-card-text v-html="$options.filters.truncate(home.event_document_one_event.title,150)"></b-card-text>
                <a :href="home.type_one == 'WEBINAR' ? `/webinar/${home.event_document_one_event.seo_url}`:`/evento/${home.event_document_one_event.seo_url}`" class="btn btn-global " :class="home.type_one == 'WEBINAR' ? 'btn-pink':'btn-celeste'" v-html="home.type_one == 'WEBINAR' ? 'Regístrate':'Más información'"></a>
              </b-card>

              <b-card class="card-styling event-webinar-card" :class="home.type_two == 'WEBINAR' ? 'webinar':'event'" v-if="home.event_document_two_event && home.event_document_two_event.register_date">
                <div class="hardcode-img-card" >
                  <img :src="home.event_document_two_event.main_image" alt="img">
                  <small class="date">{{$moment(home.event_document_two_event.register_date).format('DD/MM/YY')}}</small>
                </div>
                <!-- <h3>{{home.event_document_two_event.title}}</h3> -->
                <h3 v-if="home.type_two == 'WEBINAR'">{{otherPages[0].webinar_label}}</h3>
                <h3 v-else>{{otherPages[0].event_label}}</h3>
                
                <b-card-text v-html="$options.filters.truncate(home.event_document_two_event.title,150)"></b-card-text>
                <a :href="home.type_two == 'WEBINAR' ? `/webinar/${home.event_document_two_event.seo_url}`:`/evento/${home.event_document_two_event.seo_url}`" class="btn btn-global" :class="home.type_two == 'WEBINAR' ? 'btn-pink':'btn-celeste'" v-html="home.type_two == 'WEBINAR' ? 'Regístrate':'Más información'"></a>
              </b-card>   
        </b-card-group>
      </div>
    </section>
	<whatsapp v-if="otherPages[0].wsp_number && otherPages[0].show_wsp_number" :url="otherPages[0].wsp_number"></whatsapp>
  </div>
</template>

<script>
import Banners from "@/components/Globals/Banners"
import CardsBox from "@/components/Globals/CardsBox"
import videoPlayer from '@/components/Globals/VideoPlayer'
import preLoad from '@/components/Globals/preLoadSkeleton'
import Whatsapp from '~/components/Globals/whatsapp.vue'
export default {
  components:{
    Banners,
    CardsBox,
    videoPlayer,
    preLoad,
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
  filters:{
    truncate(value,length){
        length = length || 15;
        if (!value || typeof value !== "string") return "";
        if (value.length <= length) return value;
        return value.substring(0, length) + "...";
    }
  },
  data(){
    return{
      loading: true
    }
  },
  created () {
        this.$nextTick(function () {
           this.loading = false
       })
  },
  async asyncData({ $axios }) {    
    const seos = await $axios.$get(`/seo/`)
    const seo  = seos.filter((seo) => seo.origin == 'HOME')
    const data = await $axios.$get(`/home/`)    
    const news = await $axios.$get(`/news/`) 
	const otherPages = await $axios.$get(`/other-pages/`)
    const home = data[0]         
  return { home, news, seo, otherPages }
  }, 
}
</script>
