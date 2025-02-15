<template>
  <div class="events-section" :class="tabIndex == 1 ? 'webinars-selected':''">
    <h3 class="title mt-5">Eventos {{new Date().getFullYear()}}</h3>               
         <b-tabs content-class="mb-5 pt-sm-4 tab-global" v-model="tabIndex" justified>            
            <b-tab class="tabs-asociacion" v-for="tab in tabInfo" :key="tab.id" :title="tab.title">
                <div class="container mt-sm-5" v-if="tab.id == 0 && paginatedEvents.length > 0">
                    <div class="title-section two-filters">
                        <div class="filter align-self-center align-self-sm-end text-center">                            
                            <div class="filter-box-dropdown year-box">
                                <b-button @click.prevent="closeSide('month','event')" v-b-toggle.mesE-1 ref="monthE" variant="link text-capitalize"> {{$store.state.monthNames[mesT]}}   <b-icon icon="chevron-down" aria-hidden="true"></b-icon></b-button>
                                <b-collapse id="mesE-1" class="mt-2 ml-3">
                                    <b-card v-for="(mes,index) in eventMonthList" :key="index">                            
                                        <b-button class="hide-chevron text-capitalize" :class="mesT == mes ? 'line':''" @click.prevent="selectMonth(mes)" size="sm">{{ $store.state.monthNames[mes] }}</b-button>                                
                                    </b-card>                         
                                </b-collapse>
                            </div>
                            <div class="filter-box-dropdown">
                                <b-button @click.prevent="closeSide('theme','event')" v-b-toggle.temasE-1 ref="themeE" variant="link">{{ThemeT}}  <b-icon icon="chevron-down" aria-hidden="true"></b-icon></b-button>
                                <b-collapse id="temasE-1" class="mt-2 eventcollapse" v-if="eventsTheme != ''">
                                    <b-card v-for="theme in eventsTheme" :key="theme.id">                            
                                        <b-button :class="ThemeT == theme.name ? 'line t-barlow-bold':''" @click.prevent="selectThemeEvent(theme.name)" size="sm">{{ theme.name }}</b-button>                                
                                    </b-card>                         
                                </b-collapse>
                            </div>                                                        
                        </div>
                    </div>
                    <!-- <div class="incoming pt-lg-4">
                        <b-card @click.prevent="goTo(`/evento/${data.seo_url}`)" v-for="(data,index) in events.slice(0,1)" :key="index" class="card-styling full-width-card hover-card">      
                            <div class="hardcode-img-card" :style="`background-image:url('${data.main_image}')`"><small class="date date-big">{{ $moment(data.register_date).format('DD/MM') }}</small></div>
                            
                            <h3>{{data.title | truncate(100)}}</h3>
                            <b-card-text>
                                <span v-html="$options.filters.truncate(data.description,100)"></span>
                            </b-card-text>                                                        
                                                                                 
                        </b-card>  
                    </div> -->
                    <b-card-group class="row justify-content-sm-around paginatedCards mt-5 pl-3 pr-3 pl-sm-0 pr-sm-0">
                        <b-card @click.prevent="goTo(`/evento/${data.seo_url}`)" v-for="data in paginatedEvents"  :key="data.id" class="card-styling two-columns hover-card">      
                            <div class="hardcode-img-card">
                            <img :src="data.main_image" alt="img">                                
                            <small class="date">{{ $moment(data.register_date).format('DD/MM') }}</small>
                            </div>
                            <h3>{{data.title | truncate(100)}}</h3>
                            <b-card-text>
                                <span v-html="$options.filters.truncate(data.description,100)"></span>
                                <br><a :href="`/evento/${data.seo_url}`" class="btn btn-global btn-blank-pink">Ver {{otherPages[0].event_label}}</a>
                            </b-card-text>                                                                                    
                        </b-card>  
                    </b-card-group>
                    <button class="btn btn-global btn-pink mx-auto d-block m-4" @click="loadMoreE" v-if="currentPageE * maxPerPage < events.length">
                        Ver más
                    </button>
                </div>
                <!-- webinars -->
                <div class="container mt-sm-5" v-if="tab.id == 1 && paginatedWebinars.length > 0">
                    <div class="title-section two-filters mt-lg-5 pt-lg-4 mt-md-0 pt-md-0">
                        <div class="filter align-self-center align-self-sm-end text-center">                                                        
                                <div class="filter-box-dropdown year-box">
                                    <b-button @click.prevent="closeSide('month','webinar')" class="text-capitalize" v-b-toggle.mesW-1 variant="link" ref="monthW">{{$store.state.monthNames[mesWT]}} <b-icon icon="chevron-down" aria-hidden="true"></b-icon></b-button>
                                    <b-collapse id="mesW-1" class="mt-2 ml-3">
                                        <b-card v-for="(mes,index) in webinarMonthList" :key="index">                            
                                            <b-button :class="mesWT == mes ? 'line':''" class="hide-chevron text-capitalize" @click.prevent="selectMonthWebinar(mes)" size="sm">{{ $store.state.monthNames[mes] }}</b-button>                                
                                        </b-card>                         
                                    </b-collapse>
                                </div>
                                  <div class="filter-box-dropdown">
                                    <b-button @click.prevent="closeSide('theme','webinar')" v-b-toggle.temasW-1 variant="link" ref="themeW">{{ThemeWT}}  <b-icon icon="chevron-down" aria-hidden="true"></b-icon></b-button>
                                    <b-collapse id="temasW-1" class="mt-2 eventcollapse" v-if="webinarsTheme != ''">
                                        <b-card v-for="theme in webinarsTheme" :key="theme.id">                            
                                            <b-button :class="theme.name == ThemeWT ? 'line t-barlow-bold':''" @click.prevent="selectThemeWebinar(theme.name)" size="sm">{{ theme.name }}</b-button>                                
                                        </b-card>                         
                                    </b-collapse>
                                </div>
                            
                            
                        </div>
                    </div>
                    <!-- <div class="incoming">
                        <b-card @click.prevent="goTo(`/webinar/${data.seo_url}`)" v-for="(data,index) in webinars.slice(0,1)" :key="index" class="card-styling full-width-card hover-card">      
                            <div class="hardcode-img-card" :style="`background-image:url('${data.main_image}')`">                            
                            <small v-show="data.type != 'VIDEO'" class="date date-big">{{ $moment(data.register_date).format('DD/MM') }}</small>
                            </div>
                            <h3>{{data.title | truncate(100)}}</h3>
                            <b-card-text>
                                <span v-for="detail in data.webinar_detail" :key="detail.id"  v-html="$options.filters.truncate(detail.description,100)"></span>
                            </b-card-text>                                                        
                                                                                 
                        </b-card>  
                    </div> -->
                    <b-card-group class="row justify-content-sm-around paginatedCards mt-5">
                        <b-card @click.prevent="goTo(`/webinar/${data.seo_url}`)" v-for="(data,index) in paginatedWebinars"  :key="data.id" class="card-styling two-columns hover-card">      
                                <div class="hardcode-img-card">
                                <img :src="data.main_image" alt="img">
                                
                                <small class="date">{{ $moment(data.register_date).format('DD/MM') }}</small>
                                </div>
                                <h3>{{data.title | truncate(100)}}</h3>
                                <b-card-text>
                                    <span v-for="detail in data.webinar_detail" :key="detail.id"  v-html="$options.filters.truncate(detail.description,100)"></span>
                                    <br><a :href="`/evento/${data.seo_url}`" class="btn btn-global btn-blank-pink">Ver {{otherPages[0].webinar_label}}</a>
                                </b-card-text>                                                                                        
                        </b-card>  
                    </b-card-group>                    
                    <button class="btn btn-global btn-pink mx-auto d-block m-4" @click="loadMoreW" v-if="currentPageW * maxPerPage < webinars.length">
                        Ver más
                    </button>
                </div> 
                <div v-show="tab.id == 1 && paginatedWebinars.length == 0" class="t-blue text-center container mt-sm-5 mb-sm-5">
                    <h3>Próximamente nuevos {{otherPages[0].webinar_label}}</h3>
                </div>                                   
                <div v-show="tab.id == 0 && paginatedEvents.length == 0" class="t-blue text-center container mt-sm-5 mb-sm-5">
                    <h3>Próximamente nuevos {{otherPages[0].event_label}}</h3>
                </div>                                   
            </b-tab>
        </b-tabs>
        
        <whatsapp v-if="otherPages[0].wsp_number && otherPages[0].show_wsp_number" :url="otherPages[0].wsp_number"></whatsapp>
        <div class="bg-yellow-webinar webinar_yellow" style="background-image:url('/images/abstract-logo-bg.svg')" :class="tabIndex == 0 ? 'd-none':''">
            <div class="container yellow-content pt-2 pb-1">
                <h1>{{ eventWebinar[0].title }}</h1>
                <p class="text-center t-blue">
                    {{ eventWebinar[0].sub_title }}
                </p>    
                <div class="row links">
                    <a :href="`mailto:${eventWebinar[0].email}`" target="_blank"> <img src="/images/mail_blue.png"> {{ eventWebinar[0].email }}</a>
                    <a :href="`tel:${eventWebinar[0].mobile}`" target="_blank"> <img src="/images/phone_blue.png"> {{ eventWebinar[0].mobile }}</a>
                </div>
                
            </div>                        
        </div>
  </div>
</template>

<script>
import videoPlayer from '@/components/Globals/VideoPlayer'
import CardsBox from '@/components/Globals/CardsBox'
import Whatsapp from '~/components/Globals/whatsapp.vue'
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
            BtnCardText:'',
            mesT:'Mes',
            mesWT:'Mes',
            ThemeT:'Temas',
            ThemeWT:'Temas',
            mesE:[],
            themesE:[],
            mesW:[],
            themesW:[],
            tabInfo:[],
            news:[],
            webinars:[],
            events:[],
            eventMonthList:[],
            eventTheme:[],
            webinarMonthList:[],
            webinarTheme:[],
            monthESel:'',
            monthWSel:'',
            themeESel:'',
            themeWSel:'',
            currentPageE: 1,
            currentPageW: 1,
            maxPerPage: 5,
            showReadMore: true,
            ifIOS:false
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
    async asyncData({ $axios }) {        
        const seos = await $axios.$get(`/seo/`)
        const seo  = seos.filter((seo) => seo.origin == 'EVENT')
        const webinars = await $axios.$get(`/webinars/`)
        const events = await $axios.$get(`/events/`)
        const otherPages = await $axios.$get(`/other-pages/`)
        const eventWebinar = await $axios.$get(`/event-webinars/`)
        const webinarsTheme = await $axios.$get(`/webinars-events/theme/?webinar=true`)
        const eventsTheme = await $axios.$get(`/webinars-events/theme/?event=true`)
    return { webinars,webinarsTheme, events,eventsTheme, seo, otherPages,eventWebinar }    
    },
    components:{
        videoPlayer,
        CardsBox,
        Whatsapp
    },
    methods:{
        initializeTabInfo() {
            this.tabInfo = [
                {
                    id: 0,
                    title: this.otherPages[0].event_label,
                },
                {
                    id: 1,
                    title: this.otherPages[0].webinar_label,
                },
            ];
        },
        closeDropdown(){            
            if(this.$refs.monthB[0].ariaExpanded == 'true'){                        
                this.$root.$emit('bv::toggle::collapse', 'month-1')
            }  
            if(this.$refs.yearB[0].ariaExpanded == 'true'){                        
                this.$root.$emit('bv::toggle::collapse', 'year-2')
            }
            if(this.$refs.yearTrim[0].ariaExpanded == 'true'){                        
                this.$root.$emit('bv::toggle::collapse', 'year-1')
            }  
        },
        closeSide(type,section){            
            if(section == 'event'){
                if(type == 'month'){                                        
                    if(this.$refs.themeE[0].ariaExpanded == 'true'){                        
                        this.$root.$emit('bv::toggle::collapse', 'temasE-1')
                    }                    
                }else{
                    if(this.$refs.monthE[0].ariaExpanded == 'true'){                        
                        this.$root.$emit('bv::toggle::collapse', 'mesE-1')
                    }                    
                    
                }
            }else{
                 if(type == 'month'){                                        
                    if(this.$refs.themeW[0].ariaExpanded == 'true'){                        
                        this.$root.$emit('bv::toggle::collapse', 'temasW-1')
                    }                    
                }else{
                    if(this.$refs.monthW[0].ariaExpanded == 'true'){                        
                        this.$root.$emit('bv::toggle::collapse', 'mesW-1')
                    }                                        
                }
            }
        },
        selectedMobile(tab){            
            this.tabSelected = tab
            this.tabIndex = tab
        },
        preSelectSection(hash){
            if(hash.includes('eventos')){
                this.tabIndex = 0
                this.tabSelected = 0
            }else if(hash.includes('webinars')){                
                this.tabIndex = 1
                this.tabSelected = 1
            }
        },
        filterMonth(type){            
            if(type == 'events'){
                for(var month in this.events){
                    if(this.eventMonthList.indexOf(this.events[month].month) === -1){
                        this.eventMonthList.push(this.events[month].month)
                    }
                }
            }else if(type == 'webinars'){
                for(var monthW in this.webinars){
                    if(this.webinarMonthList.indexOf(this.webinars[monthW].month) === -1){
                        this.webinarMonthList.push(this.webinars[monthW].month)
                    }
                }
            }
            
        },         
        async selectMonth(month){                                    
            this.monthESel = month;
            this.mesT = month;        
                if(this.themeESel != ''){
                var eventSelect = await this.$axios.$get(`/events/?month=${month}&theme=${this.themeESel}`)   
            }   else{
                var eventSelect = await this.$axios.$get(`/events/?month=${month}`)   
            }        
            this.events = eventSelect
            this.$root.$emit('bv::toggle::collapse', 'mesE-1')                       
        },
        async selectThemeEvent(theme){            
                this.themeESel = theme
                if(this.monthESel != ''){
                    var themeSelect = await this.$axios.$get(`/events/?theme=${theme}&month=${this.monthESel}`)   
                }   else{
                    var themeSelect = await this.$axios.$get(`/events/?theme=${theme}`)   
                }                    
                this.events = themeSelect   
                this.ThemeT = theme;         
                this.$root.$emit('bv::toggle::collapse', 'temasE-1')                    
        },
        async selectMonthWebinar(month){                        
            if(this.themeWSel != ''){
                var webinarSelect = await this.$axios.$get(`/webinars/?month=${month}&theme=${this.themeWSel}`)   
            }   else{
                var webinarSelect = await this.$axios.$get(`/webinars/?month=${month}`)   
            }          
            this.webinars = webinarSelect 
            this.mesWT = month;
            this.monthWSel = month
            this.$root.$emit('bv::toggle::collapse', 'mesW-1')                    
        },       
        async selectThemeWebinar(theme){        
            this.themeWSel = theme
            if(this.monthWSel != ''){
                var themeSelectW = await this.$axios.$get(`/webinars/?theme=${theme}&month=${this.monthWSel}`)             
            }else{
                var themeSelectW = await this.$axios.$get(`/webinars/?theme=${theme}`)             
            }
            this.webinars = themeSelectW            
            this.ThemeWT = theme;
            this.$root.$emit('bv::toggle::collapse', 'temasW-1')            
            
        },
        goTo(url){
            this.$router.push(url)
        },   
        loadMoreE(){
            this.currentPageE += 1;
        },
        loadMoreW(){
            this.currentPageW += 1;
        }
    },
    created(){
        this.preSelectSection(this.$route.hash)
    },
    computed:{
        paginatedWebinars() {
            return this.webinars.slice(0, this.currentPageW * this.maxPerPage);
        },
        paginatedEvents() {
            return this.events.slice(0, this.currentPageE * this.maxPerPage);
        }
    },
    mounted(){
        this.filterMonth('webinars')
        this.filterMonth('events')
        this.ifIOS = (/iPad|iPhone|iPod/.test(navigator.platform) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1)) && !window.MSStream
        this.initializeTabInfo()
    }
}
</script>

<style lang="scss">
.events-section{
    .nav-tabs{
        max-width: 400px;
        display:flex!important;
        @media screen and (max-width:600px) {
            display:flex!important;
            max-width:330px;
        }
        @media screen and (max-width:320px) {
            max-width:300px;
        }
    }
}
.paginatedCards{
    @media screen and (min-width:500px) and (max-width:900px) and (orientation:landscape){
        justify-content: center!important;
    }
}
</style>