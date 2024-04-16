<template>
    <div>
        <div class="bg-blue-gradient">
            <div class="container">
                <UsersMenu />
                <h1 class="title">EXPLORA LOS DATOS</h1>
                <div id="explore-datos-slider" class="dots-rounded">
                    <VueSlickCarousel  v-bind="carruselSettings">
                        <b-card class="card-styling info no-border">
                            <img src="/images/icon-interes-prestamo.png">
                            <h3>Contribución</h3>
                            <b-card-text>
                                Aporte de la banca y empresas financieras en el crecimiento económico del país. 
                            </b-card-text>
                        </b-card>
                        <b-card class="card-styling info no-border">
                            <img src="/images/icon-prestamo.png">
                            <h3>Inclusión financiera</h3>
                            <b-card-text>
                                Acceso y uso a los productos y servicios que ofrece el sector financiero.
                            </b-card-text>
                        </b-card>
                        <b-card class="card-styling info no-border">
                            <img src="/images/salud-financiera.png">
                            <h3>Salud financiera</h3>
                            <b-card-text>
                                Capacidad de gestionar el dinero para atender las obligaciones cotidianas y planificar metas a largo plazo.
                            </b-card-text>
                        </b-card>
                    </VueSlickCarousel>
                </div>
            </div>
        </div>
        <div class="bg-sky-blue-gradient pt-5">
            <div class="container">
                <b-row>
                    <b-col sm="8" lg="9">
                        <div class="d-lg-flex justify-content-between mb-4 align-items-start">
                            <div class="text-center text-sm-left">
                                <h6 class="subtitle-chart text-center text-sm-left">Información del indicador</h6>
                                <p class="paragraph-small mb-0 text-center text-sm-left">Seleccione la dimensión y los filtros (si aplican), navega entre los resultados y descarga el reporte.</p>
                            </div>
                            <div class="d-none d-lg-block">
                                <button :disabled="indicator_data.length == 0" class="btn rounded-pill btn-share" @click="openShareModal()">
                                    <img src="/images/icon-share.png">
                                    Compartir
                                </button>
                            </div>
                        </div>
                        <div class="d-lg-flex">
                            <div class="d-sm-flex align-items-sm-center align-items-lg-start justify-content-between">
                                <div class="btns-chart">
                                    <button class="btn" :class="chartType =='line' ? 'active' : null" @click="chartType = 'line';showChart()">
                                        <img src="/images/icon-lineas.png">
                                        <span>Líneas</span>
                                    </button>
                                    <button class="btn" :class="chartType =='bar' ? 'active' : null" @click="chartType = 'bar';showChart()">  
                                        <img src="/images/icon-barras.png">
                                        <span>Barras</span>
                                    </button>
                                    <button class="btn" :disabled="flagMenuMap" :class="chartType =='map' ? 'active' : null" @click="chartType = 'map';showChart()">
                                        <img src="/images/icon-mapa.png">
                                        <span>Mapa</span>
                                    </button>
                                </div>
                                <div class="d-none d-sm-block d-lg-none ">
                                <button  :disabled="indicator_data.length == 0" class="btn rounded-pill btn-share" @click="openShareModal()">
                                        <img src="/images/icon-share.png">
                                        Compartir
                                    </button>
                                </div>
                            </div>
                            <div class="card card-chart">
                                <div class="card-body">
                                    <b-row>
                                        <b-col cols="6" sm="5"  lg="3">
                                            <b-form-group label="Dimensión">
                                                <b-form-select class="input-rounded" v-model="dimensionSelected" @change="setFiltersSelected()" >
                                                    <template #first>
                                                        <b-form-select-option :value="0" disabled>--Selecciona--</b-form-select-option>
                                                    </template>
                                                    <b-form-select-option v-for="(dimension,index) in dimensions" :key="index" :value="dimension.id">{{dimension.name}}</b-form-select-option>
                                                </b-form-select>
                                            </b-form-group>
                                        </b-col>
                                        <b-col cols="6" sm="5" lg="3">
                                            <b-form-group label="Frecuencia">
                                                <b-form-select class="input-rounded" v-model="frequencySelected" @change="SetFrequencySelected()" >
                                                    <template #first v-show="frequencies.count == 0">
                                                        <b-form-select-option :value="0" disabled>--Selecciona--</b-form-select-option>
                                                    </template>
                                                    <b-form-select-option v-for="(freq,index) in frequencies" :key="index" :value="freq.id">{{freq.name}}</b-form-select-option>
                                                </b-form-select>
                                            </b-form-group>
                                        </b-col>
                                        <b-col cols="6" sm="5" lg="6" class="d-none d-lg-block">
                                            <div class="datos">
                                                <p class="paragraph-small" v-if="indicatorSelected">
                                                    <b>Nombre: </b>{{ indicatorSelected.name }} <br>
                                                    <span v-show="false"><b>Descripción: </b>{{indicatorSelected.description}} <br></span>
                                                    <b>Fuente: </b>{{indicatorSelected.key}}
                                                </p>
                                            </div> 
                                            
                                        </b-col>
                                    </b-row>
                                    <b-row>
                                        <b-col cols="6" sm="5" lg="3">
                                            <b-form-group label="Filtro 1" v-show="filters1.length != 0 && CONSTANTS_DIMENSION_TOTAL != dimensionSelected">
                                                <b-form-select class="input-rounded" v-model="filter1Selected" @change="setFilters1Selected()" >
                                                    <template #first>
                                                        <b-form-select-option :value="0"  >--Todos--</b-form-select-option>
                                                    </template>
                                                    <b-form-select-option v-for="(filter,index) in filters1" :key="index" :value="filter.name">{{filter.name}}</b-form-select-option>
                                                </b-form-select>
                                            </b-form-group>
                                        </b-col>
                                        <b-col cols="6" lg="3">
                                            <b-form-group label="Filtro 2" v-show="filters2.length != 0 ">
                                                <b-form-select class="input-rounded" v-model="filter2Selected" @change="setFilters2Selected()">
                                                    <template #first>
                                                        <b-form-select-option :value="0"  >--Todos--</b-form-select-option>
                                                    </template>
                                                    <b-form-select-option v-for="(filter,index) in filters2" :key="index" :value="filter.name">{{filter.name}}</b-form-select-option>
                                                </b-form-select>
                                            </b-form-group>
                                        </b-col>
                                        <b-col cols="12" lg="3" class="d-lg-none">
                                            <div class="datos">
                                                <p class="paragraph-small" v-if="indicatorSelected">
                                                    <b>Nombre: </b>{{ indicatorSelected.name }} <br>
                                                    <span v-show="false"><b>Descripción: </b>{{indicatorSelected.description}} <br></span>
                                                    <b>Fuente: </b>{{indicatorSelected.key}}
                                                </p>
                                            </div>
                                        </b-col>
                                    </b-row>
                                    <div class="content-chart" v-show="chartType != 'map'">
                                        <div id="chart">
                                            <client-only>
                                                <apexchart ref="chartLine" :type="chartType" height="auto" :options="chartOptions" :series="chartSeries">
                                                </apexchart>
                                            </client-only>
                                        </div>
                                    </div>

                                    <div v-show="chartType == 'map'"  >
                                        <div class="text-right">
                                            <b-dropdown size="sm" right variant="link" toggle-class="text-decoration-none" no-caret>
                                                <template #button-content>
                                                    <b-icon icon="list"></b-icon>
                                                </template>
                                                <b-dropdown-item @click="exportChartMap('png')">PNG</b-dropdown-item>
                                                <b-dropdown-item @click="exportChartMap('svg')">SVG</b-dropdown-item>
                                            </b-dropdown>
                                        </div>
                                        <div  ref="chartMap"  id="chartMap" style="height: 450px;" >
                                        </div>
                                        <div class="text-center">
                                            <span  v-for="(item,index) in chartMapYears" :key="index" >
                                                <a  @click.prevent="selectChartMapYear(item.year)" class="m-2 btn btn-sm " :class="yearSelected == item.year ? 'btn-pink':'btn-primary'" >{{item.year}}</a>
                                            </span>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </div>
                        <div class="d-blok d-sm-none mt-4">
                            <button class="btn rounded-pill btn-share m-auto" @click="openShareModal()">
                                <img :disabled="indicator_data.length == 0" src="/images/icon-share.png">
                                Compartir
                            </button>
                        </div>
                        <div class="d-sm-none">
                            <div v-if="indicator_data.length > 0" class="d-lg-flex justify-content-between my-sm-4 align-items-start">
                                <h1 class="title pb-0">DATOS</h1>
                                <div class="btn rounded-pill btn-download mt-0 d-none d-sm-block">
                                    Descargar 
                                    <span>
                                        <a @click.prevent="descargarReporte('csv')">CSV</a> 
                                        / 
                                        <a @click.prevent="descargarReporte('excel')">Excel</a>
                                    </span>
                                </div>
                            </div>
                            <b-button-toolbar key-nav v-if="indicator_data.length > 0">
                                <b-button-group class="mx-1">
                                    <b-button v-if="indicator_data_info.previous" @click="loadPreviousPage" v-show="false">&lsaquo;</b-button>
                                </b-button-group>
                                <b-button-group class="mx-1" v-if="indicator_data_info && indicator_data_info.count > indicator_data.length">
                                    <b-button v-for="page in totalPages()" :key="page" @click="getData(page)">{{ page }}</b-button>
                                </b-button-group>
                                <b-button-group class="mx-1">
                                    <b-button v-if="indicator_data_info.next" @click="loadNextPage"  v-show="false">&rsaquo;</b-button>
                                </b-button-group>
                            </b-button-toolbar>
                        </div>

                        <div class="d-sm-none text-center">
                            <div class="btn rounded-pill btn-download mt-4 w-100">
                                Descargar 
                                <span>
                                    <a @click.prevent="descargarReporte('csv')">CSV</a> 
                                    / 
                                    <a @click.prevent="descargarReporte('excel')">Excel</a>
                                </span>
                            </div>
                        </div>
                    </b-col>
                    <b-col sm="4" lg="3">
                        <div class="indicadores">
                            <img src="/images/hombre-indicadores.png">
                            <div class="card-indicador">
                                <div class="card-body">
                                    <h6 class="title">INDICADORES</h6>
                                    <b-form-group label="Buscador">
                                        <b-form-input class="input-rounded"  placeholder="Escribe para empezar..."
                                            v-model="searchIndicator" @input="searchingIndicators(topicSelected, searchIndicator)">
                                        </b-form-input>
                                    </b-form-group>
                                    <b-form-group label="Temática">
                                        <b-form-select class="input-rounded" v-model="topicSelected" @change="searchingIndicators(topicSelected, searchIndicator)" >
                                            <template #first>
                                                <b-form-select-option :value="0" >--Selecciona--</b-form-select-option>
                                            </template>
                                            <b-form-select-option v-for="(topic,index) in topics" :key="index" :value="topic.id">{{topic.name}}</b-form-select-option>
                                        </b-form-select>
                                    </b-form-group>
                                    <b-form-group class="mt-4" label="Título tema o sección"></b-form-group>
                                </div>
                                <ul>
                                    <li :class="indicatorSelected.id == indicator.id ? `active`:''" v-for="(indicator,index) in indicators" :key="index"  >
                                        <p>
                                            <b>Nombre:<br></b>{{ indicator.name }} <br>
                                            <span v-show="false"><b>Descripción:<br></b>{{  indicator.description }} <br></span><br>
                                            <b>Fuente:<br></b>{{indicator.key}}
                                        </p>
                                        <input type="radio"  :id="`indicador` + indicator.id"   :name="`indicador` + indicator.id" 
                                                    :value="indicator.id"  @change="selectIndicator(indicator)"   
                                                    :checked="indicator.id == indicatorSelected.id"
                                        >
                                    </li>
                                      
                                </ul>
                            </div>
                        </div>
                    </b-col>
                </b-row>
                <div class="d-none d-sm-block">
                    <div v-if="indicator_data.length > 0" class="d-lg-flex justify-content-between my-sm-4 align-items-start">
                        <h1 class="title pb-0">DATOS</h1>
                        <div class="btn rounded-pill btn-download mt-0 d-none d-sm-block">
                            Descargar 
                            <span>
                                <a @click.prevent="descargarReporte('csv')">CSV</a> 
                                / 
                                <a @click.prevent="descargarReporte('excel')">Excel</a>
                            </span>
                        </div>
                    </div>
                    <div v-if="indicator_data.length > 0">
                        <b-table responsive id="tbl-datos" striped hover :items="indicator_data">

                        </b-table>
                        <!-- <button  v-if="indicator_data_info.previous" @click="loadPreviousPage" v-show="false">Previous</button>
                        <button  v-if="indicator_data_info.next" @click="loadNextPage"  v-show="false">Next</button>

                        <div v-if="indicator_data_info && indicator_data_info.count > indicator_data.length">
                            <button v-for="page in totalPages()" :key="page" @click="getData(page)">
                            {{ page }}
                            </button>
                        </div> -->
                        <b-button-toolbar key-nav v-if="indicator_data.length > 0">
                            <b-button-group class="mx-1">
                                <b-button v-if="indicator_data_info.previous" @click="loadPreviousPage">&lsaquo;</b-button>
                            </b-button-group>
                            <b-button-group class="mx-1" v-if="indicator_data_info && indicator_data_info.count > indicator_data.length">
                                <b-button v-for="page in totalPages()" :key="page" @click="getData(page)">{{ page }}</b-button>
                            </b-button-group>
                            <b-button-group class="mx-1">
                                <b-button v-if="indicator_data_info.next" @click="loadNextPage">&rsaquo;</b-button>
                            </b-button-group>
                        </b-button-toolbar>
                    </div>
                </div>
            </div>
            <b-modal id="modal-share" hide-header centered hide-footer>
                <div class="modal-close" @click="$bvModal.hide('modal-share')">
                    <img src="/images/icon-close.svg">
                </div>
                <div class="d-block" v-if="dimensions.length != 0">
                    <h1 class="title pb-1">Compartir</h1>
                     
                    <div class="card card-chart mb-4">
                        <div class="card-body pb-4">
                            <div class="datos mb-3">
                                <p class="paragraph-small">
                                    <b>Nombre: </b>{{indicatorSelected.name}} <br>
                                    <b>Fuente: </b>{{indicatorSelected.key}}<br>
                                    <b>Dimensión: </b>{{getDimensionName()}}<br>
                                    <b>Frecuencia: </b>{{getFrequencyName()}}<br>
                                    <span v-if="filter1Selected != '0'"><b>Filtro 1: </b>{{filter1Selected == '0' ? '-' : filter1Selected}}<br></span>
                                    <span v-if="filter2Selected != '0'"><b>Filtro 2: </b>{{filter2Selected == '0' ? '-' : filter2Selected}}<br></span>
                                    <span v-if="yearSelected != 0"><b v-if="chartType=='map'">Año: </b>{{yearSelected == 0 ? '' : yearSelected}}</span>
                                    
                                </p>
                            </div>
                            <div class="content-chart">
                                <iframe :class="chartType == 'map' ? 'chart-map' : '' " width="527" height="330" frameBorder='0' scrolling="no"  :src="shareLink"></iframe>
                            </div>
                        </div>
                    </div>
                    <b-form-group label="Código para embeber">
                        <b-form-textarea row="4" class="input-rounded" v-model="shareEmbedCode">
                        </b-form-textarea>
                    </b-form-group>
                    <div class="d-sm-flex justify-content-between align-items-start text-center text-sm-left">
                        <div>
                            <p class="paragraph-small mb-2"><b>Compartir en</b></p>
                            <div class="rrss">
                                <img src="/images/icon-fb.png" @click="shareFacebook();">
                                <img src="/images/icon-twtt.png" @click="shareTwitter();">
                                <img src="/images/icon-in.png" @click="shareLinkedn();">
                            </div>
                        </div>
                        <button class="btn rounded-pill btn-share mx-auto mt-4 mt-sm-0 mr-sm-0" v-b-modal.modal-share>
                            <img src="/images/icon-share.png">
                            Compartir
                        </button>
                    </div>
                </div>
            </b-modal>
        </div>
    </div>
</template>
<style lang="scss">
    .subtitle-chart {
        font-family: Roboto-flex;
        font-size: 20px;
        font-weight: 700;
        color: #001D87;
        margin-bottom: .2rem;
        @media screen and (max-width:600px) {
            font-size: 35px;
        }
    }
    .btn-share {
        min-width: auto !important;
        display: flex;
        align-items: center;
        justify-content: center;
        padding: 5px 16px;
        img {
            margin-right: 8px;
        }
    }
    .btn-download {
        padding: 5px 16px;
        span {
            margin-left: 20px;
        }
        a {
            color: #001D87;
            text-decoration: underline;
        }
    }
    #explore-datos-slider {
        @media screen and (min-width:601px) {
            .card-styling.info {
                height: 227px;
            }
            .slick-slide {
                padding: 12px;
                img {
                    display: inline-block;
                }
            }
        }
        @media screen and (min-width:601px) and (max-width:900px) {
            margin-left: -6%;
            margin-right: -6%;
            .card-styling.info {
                height: 187px !important;
                &.no-border img {
                    max-height: 46px;
                }
                .card-body {
                    padding: 20px 25px 30px;
                }
            }
        }
    }

    #container {
        width: 100%;
        height: 100%;
        margin: 0;
        padding: 0;
    }

    .anychart-credits {
        display:none
    }

    .btn-pink {
        background-color: #F142AF;
        color: #ffffff;
    }

    .apexcharts-title-text{
        margin-top: 10px;
    }
    
</style>
<script>
import UsersMenu from '@/components/Globals/UsersMenu.vue'
import VueApexCharts from 'vue-apexcharts'
import VueAnychart from '@/components/VueAnychart'
import Anychart from 'anychart'
import 'anychart/dist/js/anychart-exports.min.js'; 
import * as dataPeru from './peru.js'
import loadingTemplate from '@/components/Loading'

export default {
    components:{
        UsersMenu,
        'apexchart': VueApexCharts,
        VueAnychart,
        loadingTemplate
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
        const seo  = seos.filter((seo) => seo.origin == 'OURASSOCIATION') //TODO: CAMBIAR POR EL SEO CORRECTO     
          
        return { seo }
    },  
    data() {
        return {
            Anychart: Anychart,
            searchIndicator:'',
            topcis:[],
            dimensions:[],
            frequencies:[],
            filters1:[],
            filters2:[],
            indicators:[],    
            topicSelected: 0,
            indicatorSelected:{},
            dimensionSelected:0,
            frequencySelected:0,
            filter1Selected:"0",
            filter2Selected:"0", 
            yearSelected:0,
            filterType:"1",
            isEmpty:false,
            flagMenuMap:true,

            chartType: 'line',
            chartSeries: [],
            chartOptions: {
                chart: {
                    zoom: {
                        enabled: false
                    }
                },
                dataLabels: {
                    enabled: true
                },
                stroke: {
                    curve: 'straight'
                },
                grid: {
                    row: {
                    colors: ['#f3f3f3', 'transparent'], // takes an array which will be repeated on columns
                    opacity: 0.5
                    },
                },
                xaxis: {
                    
                },
                title: {
                    text: "",
                    align: 'left',
                    margin: 10,
                    offsetX: 0,
                    offsetY: 0,
                    floating: false,
                    style: {
                        fontSize:  ['15px'],
                        fontWeight:  '600',
                        color:  '#263238', 
                        lineHeight: '24px',
                        fontFamily: 'Roboto-flex'
                    },
                },
                subtitle: {
                    text: "",
                    align: 'left',
                    margin: 46,
                    offsetX: 0,
                    offsetY: 21,
                    floating: false,
                    style: {
                        fontSize:  '13px',
                        fontWeight:  'normal',
                        color:  '#9699a2'
                    },
                }
            },
            chart_data: [],
            indicator_data: [],
            indicator_data_info: {},
            pageSize:10,
            chartMap: null,
            chartMapDataSet: null,
            chartMapSeries:null,
            CONSTANTS_DIMENSION_TOTAL: 6, 
            dataPeruEquiv: [{"id":"PE.3341","name":0},
                            {"id":"PE.LB","name":"lambayeque"},
                            {"id":"PE.PI","name":"piura"},
                            {"id":"PE.TU","name":"tumbes"},
                            {"id":"PE.AP","name":"apurímac"},
                            {"id":"PE.AR","name":"arequipa"},
                            {"id":"PE.CS","name":"cusco"},
                            {"id":"PE.MD","name":"madre de dios"},
                            {"id":"PE.PU","name":"puno"},
                            {"id":"PE.MQ","name":"moquegua"},
                            {"id":"PE.TA","name":"tacna"},
                            {"id":"PE.AN","name":"ancash"},
                            {"id":"PE.CJ","name":"cajamarca"},
                            {"id":"PE.HC","name":"huánuco"},
                            {"id":"PE.LL","name":"la libertad"},
                            {"id":"PE.PA","name":"pasco"},
                            {"id":"PE.SM","name":"san martín"},
                            {"id":"PE.UC","name":"ucayali"},
                            {"id":"PE.AM","name":"amazonas"},
                            {"id":"PE.LO","name":"loreto"},
                            {"id":"PE.AY","name":"ayacucho"},
                            {"id":"PE.LR","name":"lima provincia"},
                            {"id":"PE.HV","name":"huancavelica"},
                            {"id":"PE.IC","name":"ica"},
                            {"id":"PE.JU","name":"junín"},
                            {"id":"PE.148","name":"lima"}],
            carruselSettings: {
                slidesToShow: 3,
                swipe: false,
                arrows: false,
                responsive: [
                    {
                        breakpoint: 600,
                        settings: {
                            slidesToShow: 1,
                            swipe: true,
                            dots: true
                        }
                    }
                ]
            },
            chartMapYears:[],
            shareLink:"",
            shareEmbedCode:""
        }
    },
    methods:{
        async searchingIndicators(topic, text){     
            this.$nextTick(() => {
                this.$nuxt.$loading.start()
            })
            //this.$nuxt.$loading.start()        
            this.isEmpty = false;       
            this.indicatorSelected = {};

            this.dimensionSelected = 0;
            this.dimensions = [];
            this.limpiarFiltros();
            this.limpiarChart();

            var selected = await this.$axios.$get(`/cnif/indicators/${topic}/?term=${text}`)
            this.$nuxt.$loading.finish()
            this.indicators = selected
            this.isEmpty = (this.indicators.length == 0) ? true : false
        
        },
        async selectIndicator(item){
            
            this.$nuxt.$loading.start()
            this.indicatorSelected = item;
            this.dimensionSelected = 0;
            this.frequencySelected = 0;
            this.dimensions = [];
            this.frequencies = [];
            this.limpiarFiltros();
            this.limpiarChart();

            this.indicator_data=[];
            this.indicator_data_info= {}

            this.dimensions = await this.$axios.$get(`/cnif/indicators/${item.id}/dimensions`)

            this.reorderDimensions();
        
            this.frequencies = await this.$axios.$get(`/cnif/indicators/${item.id}/frequencies`)
            this.frequencySelected = this.frequencies[0].id
            this.$nuxt.$loading.finish()
           
        },
        async setFiltersSelected(){
            this.limpiarFiltros();
            this.limpiarChart();
            this.indicator_data=[];
            if(this.dimensionSelected != this.CONSTANTS_DIMENSION_TOTAL){
                this.$nuxt.$loading.start()
                this.filters1 = await this.$axios.$get(`/cnif/indicators/${this.indicatorSelected.id}/dimensions/${this.dimensionSelected}/filters1`)
                
                let filters2  = await this.$axios.$get(`/cnif/indicators/${this.indicatorSelected.id}/dimensions/${this.dimensionSelected}/filters2`)
                if(filters2.length > 0){
                  
                    this.filters2 = filters2
                }
                this.$nuxt.$loading.finish()
            } 

            //this.getChartData()
            this.showChart()

            //VALIDAR SI SE ACTIVARA EL MENU DE MAPAS
     
            var objDimension = this.dimensions.find(obj => {
                return obj.id === this.dimensionSelected
            })
            if(objDimension.name.toLowerCase().includes('departamento')){
                this.flagMenuMap = false;

            } else{
                this.flagMenuMap = true;
            }

        },
        async SetFrequencySelected(){
            this.limpiarChart();
            if(this.dimensionSelected == this.CONSTANTS_DIMENSION_TOTAL){
                this.showChart()
            }else{
                if(this.filters1.length == 0){
                    this.$nuxt.$loading.start()
                    this.filters1 = await this.$axios.$get(`/cnif/indicators/${this.indicatorSelected.id}/dimensions/${this.dimensionSelected}/filters1`)
                    this.$nuxt.$loading.finish()
                }else{
                    this.showChart()
                }
            }
        },
        async setFilters1Selected(){
            this.showChart()
        },
        async setFilters2Selected(){
            this.showChart()
        },
        async getChartData(){
            this.$nuxt.$loading.start()
            this.chart_data = await this.$axios.$get(`/cnif/indicators/${this.indicatorSelected.id}/chart?dimension_id=${this.dimensionSelected}&frecuency_id=${this.frequencySelected}&filter1=${this.filter1Selected}&filter2=${this.filter2Selected}`)
             
            this.$refs.chartLine.updateSeries([{
                name: 'Valor',
                data: this.chart_data.map(item => { return item.value })
            }])

            this.$refs.chartLine.updateOptions({
                xaxis: {
                    categories: this.chart_data.map(item => { return item.month + '-' + item.year })
                },
                title:{
                    text:[`Indicador:`,`${this.indicatorSelected.name.trim()}`]
                },
                subtitle:{
                    text: `Fuente: ${this.indicatorSelected.key}`
                }
            })
 

            await this.getData(1);
            this.$nuxt.$loading.finish()
        },
        async getData(page = 1){
            this.$nuxt.$loading.start()
            
            this.indicator_data_info = await this.$axios.$get(`/cnif/indicators/${this.indicatorSelected.id}/list?page=${page}&page_size=${this.pageSize}&dimension_id=${this.dimensionSelected}&frecuency_id=${this.frequencySelected}&filter1=${this.filter1Selected}&filter2=${this.filter2Selected}`)
            
            
            this.indicator_data = this.indicator_data_info.results.map(item => { 
                return { 
                    "Indicador" : item.indicator, 
                    "Dimensión" : item.dimension, 
                    "Filtro 1" : item.valueindicator01, 
                    "Filtro 2" : item.valueindicator02, 
                    "Valor" : item.value, 
                    "Tipo" : item.type,
                    "Fuente" : item.source, 
                    "Frecuencia" : item.frequency, 
                    "Fecha" : item.date    
                } 
            });
            this.$nuxt.$loading.finish()
        },
        totalPages() {
            if (this.indicator_data_info) {
                return Math.ceil(this.indicator_data_info.count / this.pageSize);
            }
            return 0;
        },
        loadPreviousPage() {
            if (this.indicator_data_info.previous) {
                this.getData(this.indicator_data_info.previous);
            }
        },
        loadNextPage() {
            if (this.indicator_data_info.next) {
                this.getData(this.indicator_data_info.next);
            }
        },
        getChartMap(){
       
            var map = anychart.map();
            this.chartMapDataSet = anychart.data.set([])

            // create choropleth series
            this.chartMapSeries = map.choropleth(this.chartMapDataSet);

            // set geoIdField to 'id', this field contains in geo data meta properties
            this.chartMapSeries.geoIdField('id');
  

            // set map color settings
            //series.colorScale(anychart.scales.linearColor('#deebf7', '#3182bd'));
            //scale.colors(['#26B2A6', '#4FC5E9', '#175EDA']);
            //this.chartMapSeries.colorScale(scale);  
            this.chartMapSeries.hovered().fill('#ddd');  
            map.geoData(anychart.maps['peru']);
            
            let legend = map.legend(true);
            map.legend().itemsSourceMode('categories').position("bottom").align("left").itemsLayout("vertical").positionMode("inside").margin(25);
 

            var title = map.title();
            title.enabled(true);
            title.text("");
            title.useHtml(true);

            map.container(this.$refs.chartMap);  
            map.draw();

            this.chartMap = map;

            

        },
        async showChart(){
            //this.chartType = chartType
            if(this.chartType != 'map'){
                this.getChartData(); 
            }else{
                this.yearSelected = 0;
                this.getChartMapData()
                
            }
        },
        async getChartMapData(){
            this.$nuxt.$loading.start()
            this.getCharMapYears();
 

            var objDimension = this.dimensions.find(obj => {
                return obj.id === this.dimensionSelected
            })
            if(objDimension.name.toLowerCase().startsWith("departamento")){
                this.filterType = 1; //SI DIMENSION EMPIEZA CON 'DEPARTAMENTO'
            }else if(objDimension.name.toLowerCase().endsWith("departamento")){
                this.filterType = 2; //SI DIMENSION TERMINA CON 'DEPARTAMENTO'
            }

            let data = await this.$axios.$get(`/cnif/indicators/${this.indicatorSelected.id}/chartMap?dimension_id=${this.dimensionSelected}&frecuency_id=${this.frequencySelected}&year=${this.yearSelected}&filterType=${this.filterType}&filter1=${this.filter1Selected}&filter2=${this.filter2Selected}`)
            
            if(data != null && data.length > 0){
                this.yearSelected = data[0].year
                let dataPeruEquiv = this.dataPeruEquiv;

                let datosMap =  data.map(item => { 
                     return {   "name" : item.group, 
                                "value" : parseFloat(item.value),
                                "id": dataPeruEquiv.some((oo) => oo.name  === item.group.toLowerCase()) 
                                                    ? dataPeruEquiv.find(o => {return o.name === item.group.toLowerCase() }).id : "0"
                            } 
                    })
    
                this.chartMapDataSet.data(datosMap)  
                
                var arrValues =  data.map(i => { return  parseFloat(i.value)});

                var minValue = Math.min.apply(null, arrValues);
                var maxValue = Math.max.apply(null, arrValues);
                var diff = maxValue - minValue;
                var range = Math.round(diff/3) ;
               
                var scale = anychart.scales.ordinalColor([
                    {less: Math.floor(minValue) + range},
                    {from: Math.floor(minValue) + range, to: Math.ceil(maxValue) - range},
                    {greater: Math.ceil(maxValue) - range}
                ]);
 
                //scale.colors(['#26B2A6', '#4FC5E9', '#175EDA']);
                this.chartMapSeries.colorScale(scale);  



                var title = `Indicador: ${this.indicatorSelected.name} <br> Fuente: ${this.indicatorSelected.key} | Año: ${this.yearSelected}`
                this.chartMap.title().text(title).fontWeight(500)
               
            }
            

            await this.getData(1);
            this.$nuxt.$loading.finish()
        },
        async getCharMapYears(){

            this.chartMapYears = await this.$axios.$get(`/cnif/indicators/${this.indicatorSelected.id}/chartListYears?dimension_id=${this.dimensionSelected}&frecuency_id=${this.frequencySelected}&filter1=${this.filter1Selected}&filter2=${this.filter2Selected}`)
        },
        selectChartMapYear(year){
            this.yearSelected = year;
            this.getChartMapData()
        },
        limpiarFiltros(){
             
            this.filter1Selected = "0";
            this.filter2Selected = "0";
           
            this.filters1 = [];
            this.filters2 = [];
        },
        limpiarChart(){
            if(this.$refs.chartLine !=null){
                    this.$refs.chartLine.updateSeries([{
                    name: 'Valor',
                    data: []
                }])
                this.$refs.chartLine.updateOptions({
                    xaxis: {
                        categories: []
                    }
                })
            }
            
        },
        
        descargarReporte: function(type) {
            this.$nuxt.$loading.start()
            let url = "";
            let title = "";
            let type_ext = "";
            if(type == 'excel'){
                url = `/cnif/indicators/${this.indicatorSelected.id}/report/excel?dimension_id=${this.dimensionSelected}&frecuency_id=${this.frequencySelected}&filter1=${this.filter1Selected}&filter2=${this.filter2Selected}`
                title = "ReporteIndicadores.xlsx"
                type_ext =  "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            }else if(type == 'csv'){
                url = `/cnif/indicators/${this.indicatorSelected.id}/report/csv?dimension_id=${this.dimensionSelected}&frecuency_id=${this.frequencySelected}&filter1=${this.filter1Selected}&filter2=${this.filter2Selected}`
                title = "ReporteIndicadores.csv"
                type_ext = "text/csv"
            }
         
            this.$axios({
                method: 'post',
                url,
                responseType: 'arraybuffer',
            })
            .then((response) => {
                this.forceFileDownload(response, title, type_ext)
                
            })
            .catch(() => console.log('error occured'))
        },  
        forceFileDownload(response, title,type_ext) {
             
            const url = window.URL.createObjectURL(new Blob([response.data], { type: type_ext}))
            const link = document.createElement('a')
            link.href = url
            link.setAttribute('download', title)
            document.body.appendChild(link)
            link.click()
            this.$nuxt.$loading.finish()
        },
        openShareModal(){
            let filters = this.obtenerFiltros();

            let baseUrl = process.env.baseUrl ;
            this.shareLink = baseUrl + `/inclusion-financiera/share?${filters}`;
            console.log("shareLink: " + this.shareLink)

            this.shareEmbedCode = `<iframe src="${this.shareLink}" width='450' height='300' frameBorder='0' scrolling="no" ></iframe>`
            
            this.$bvModal.show('modal-share') 
        },
        getDimensionName(){
 
            var obj = this.dimensions.find(obj => { return obj.id === this.dimensionSelected });
            if(obj != null ){
                return obj.name
            }
            return ""
        },
        getFrequencyName(){
 
            var obj = this.frequencies.find(obj => { return obj.id === this.frequencySelected });
            if(obj != null ){
                return obj.name
            }
            return ""
        },
        shareFacebook(){
            var url = "https://www.facebook.com/sharer/sharer.php?"
            let filters = this.obtenerFiltros().replaceAll('&', '%26');
            
            let baseUrl = process.env.baseUrl + `/inclusion-financiera/explore-datos?q=1%26${filters}`;
            url = url + "u=" +baseUrl 

            console.log("share FB URL: " + url)
            window.open(url)
        },
        shareTwitter(){
            var url = "https://twitter.com/intent/tweet?"
            let filters = this.obtenerFiltros().replaceAll('&', '%26');
            let baseUrl = process.env.baseUrl + `/inclusion-financiera/explore-datos?q=1%26${filters}`;

            url = url + "text=" + baseUrl

            console.log("share TW URL: " + url)
            window.open(url)
        },
        shareLinkedn(){
            var url = "https://www.linkedin.com/shareArticle?mini=true"
            let filters = this.obtenerFiltros().replaceAll('&', '%26').replaceAll('=', '%3D');
            let baseUrl = process.env.baseUrl + `/inclusion-financiera/explore-datos?q%3D1%26${filters}`;
            url = url + "&url=" + baseUrl

            console.log("share linkedn URL: " + url)
            window.open(url)
        },
        obtenerFiltros(){
            let filters = `ind=${this.indicatorSelected.id}&dim=${this.dimensionSelected}&freq=${this.frequencySelected}&f1=${this.filter1Selected}&f2=${this.filter2Selected}&chartType=${this.chartType}`
            
            if(this.chartType=='map'){
                filters = filters + `&year=${this.yearSelected}&fType=${this.filterType}`
            }

            return filters;
        },
        async preLoadInfo(){
            let indicatorId = parseInt(this.$route.query.ind, 10);
            
            this.indicatorSelected = this.indicators.find(obj => {
                return obj.id === indicatorId
            })
 
			this.dimensions = await this.$axios.$get(`/cnif/indicators/${indicatorId}/dimensions`)
        
            this.reorderDimensions();
            

            this.frequencies = await this.$axios.$get(`/cnif/indicators/${indicatorId}/frequencies`)
            this.frequencySelected = this.frequencies[0].id

            this.dimensionSelected = parseInt(this.$route.query.dim, 10);
            this.frequencySelected = parseInt(this.$route.query.freq, 10);

            if(this.dimensionSelected != this.CONSTANTS_DIMENSION_TOTAL){
                 
                this.filters1 = await this.$axios.$get(`/cnif/indicators/${this.indicatorSelected.id}/dimensions/${this.dimensionSelected}/filters1`)
                
                let filters2  = await this.$axios.$get(`/cnif/indicators/${this.indicatorSelected.id}/dimensions/${this.dimensionSelected}/filters2`)
                if(filters2.length > 0){
                  
                    this.filters2 = filters2
                }
                 
            } 

            this.filter1Selected = this.$route.query.f1;
            this.filter2Selected = this.$route.query.f2;
            this.chartType = this.$route.query.chartType != null ? this.$route.query.chartType : 'line';


            
            this.yearSelected = this.$route.query.year;
            this.filterType = this.$route.query.fType;
            
            this.showChart()
        },
         
        exportChartMap(type) {
            if (this.chartMap) {
                
                switch (type) {
                    case 'png':
                        this.chartMap.saveAsPng({"width": 360,
                            "height": 500,
                            "quality": 0.3,
                            "filename": `${this.indicatorSelected.name}`});
                        break;
                    case 'svg':
                        this.chartMap.saveAsSvg({
                            "paperSize": "A4",
                            "landscape": false,
                            "filename": `${this.indicatorSelected.name}`});
                        break;
                    default:
                        break;
                }
                

                //this.chartMap.exportToPng('my_chart.png');
            }
        },
        reorderDimensions(){
            var dimensionTotal = this.dimensions.find(obj => {
                    return obj.name === "Total"
            });

            if(dimensionTotal != null){
                this.dimensions = this.dimensions.filter(function (obj) {
                    return obj.name !== 'Total';
                });
                
                this.dimensions.push(dimensionTotal)
            }
        }
    },
    async mounted(){     
       
        this.getChartMap();
        this.topics = await this.$axios.$get(`/cnif/topics/`)
        await this.searchingIndicators(this.topicSelected, "")     
         
        if(this.$route.query.q != undefined){
            this.preLoadInfo()
        
        }
    }
    
}
</script>