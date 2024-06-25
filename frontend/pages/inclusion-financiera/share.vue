<template>
    <div>
      
        <div class="pt-2">
            <div class="container pl-0 pr-0 ml-0 mr-0">
                <b-row>
                    <b-col sm="12" lg="12">
                        <div class="d-lg-flex">
                            <div class="card card-chart">
                                <div id="chart" v-show="chartType != 'map'">
                                    <client-only>
                                         
                                        <apexchart ref="chartLine" :type="chartType" height="auto" :options="chartOptions" :series="chartSeries">
                                        </apexchart>
                                    </client-only>
                                </div>

                                <div v-show="chartType == 'map'"  >
                                    <div  ref="chartMap"  id="chartMap" style="height: 380px;" >
                                    </div>
                                </div>
                            </div>
                        </div>
                        
                       
                    </b-col>
                    
                </b-row>
              
            </div>
             
        </div>
    </div>
</template>
<style lang="scss">
    .subtitle-chart {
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
    
</style>
<script>

//import VueApexCharts from 'vue-apexcharts'
import VueAnychart from '@/components/VueAnychart'
import Anychart from 'anychart'
import dataPeru from './peru_data'
import loadingTemplate from '@/components/Loading'

export default {
    components:{ 
        [process.browser && 'apexchart']: () => import('vue-apexcharts'),
        VueAnychart,
        loadingTemplate
    },
    layout:"empty",
    data() {
        return {
            Anychart: Anychart,
             
            indicatorSelected:{},
            dimensionSelected:0,
            frequencySelected:0,
            filter1Selected:"0",
            filter2Selected:"0", 
            filterType:"1",
            yearSelected:0,
            isEmpty:false, 

            chartType: 'line',
            chartSeries: [],
            chartOptions: {
                chart: {
                    zoom: {
                    enabled: false
                    }
                },
                dataLabels: {
                    enabled: true,
                    formatter: function (val, opts) {

                        if(val != null){
                            return new Intl.NumberFormat('es-PE' , {minimumFractionDigits: 2}).format(val)
                        }
                        return  val;
                    },
                    /*style: {
                        fontSize: '10px' , fontWeight:500
                    }*/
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
                yaxis: {
                    labels: {
                        formatter: function(val) {
                            if(val != null){
                                return new Intl.NumberFormat('es-PE' , {minimumFractionDigits: 2, maximumFractionDigits: 2}).format(val)
                            }
                            return  val;
                        }
                    }
                },
                title: {
                    text: "",
                    align: 'left',
                    margin: 10,
                    offsetX: 0,
                    offsetY: 0,
                    floating: false,
                    style: {
                        fontSize:  '15px',
                        fontWeight:  'bold',
                        color:  '#263238'
                    },
                },
                subtitle: {
                    text: "",
                    align: 'left',
                    margin: 20,
                    offsetX: 0,
                    offsetY: 21,
                    floating: false,
                    style: {
                        fontSize:  '14px',
                        fontWeight:  'normal',
                        color:  '#9699a2'
                    },
                }
            },
            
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
            decimalFormatter: new Intl.NumberFormat('es-PE' , {minimumFractionDigits: 2})
        }
    },
    methods:{
        
        async getChartData(){
            //this.$nuxt.$loading.start()
            let chart_data = await this.$axios.$get(`/cnif/indicators/${this.indicatorSelected.id}/chart?dimension_id=${this.dimensionSelected}&frecuency_id=${this.frequencySelected}&filter1=${this.filter1Selected}&filter2=${this.filter2Selected}`)
             
            this.$refs.chartLine.updateSeries([{
                name: 'Valor',
                data: chart_data.map(item => { return item.value })
            }])
            
            this.$refs.chartLine.updateOptions({
                xaxis: {
                    categories: chart_data.map(item => { return item.month + '-' + item.year })
                },
                yaxis: {
                    labels: {
                        formatter: function(val) {
                            if(val != null){
                                return new Intl.NumberFormat('es-PE' , {minimumFractionDigits: 2, maximumFractionDigits: 2}).format(val)
                            }
                            return  val;
                        }
                    }
                }
                ,
                title:{
                    text: `Indicador: ${this.indicatorSelected.name}`
                },
                subtitle:{
                    text: `Fuente: ${this.indicatorSelected.key}`
                },
                 
            })
 
            //this.$nuxt.$loading.finish()
        },
         
        getChartMap(data){
       
            var map = anychart.map();
            var chartMapDataSet = anychart.data.set(data)

            // create choropleth series
            var series = map.choropleth(chartMapDataSet);

            // set geoIdField to 'id', this field contains in geo data meta properties
            series.geoIdField('id');

            // set map color settings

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
            series.colorScale(scale);  

            //series.colorScale(anychart.scales.linearColor('#deebf7', '#3182bd'));
            series.hovered().fill('#ddd');  
             
            //map.geoData(anychart.maps['peru']);
            map.geoData(dataPeru);

            let legend = map.legend(true);
            map.legend().itemsSourceMode('categories').position("bottom").align("left").itemsLayout("vertical").positionMode("inside").margin(25);
 

 
            var titleMap = `Indicador: ${this.indicatorSelected.name} | Año: ${this.yearSelected}`
          
            var title = map.title();
            title.enabled(true);
            title.text(titleMap);
            title.useHtml(true);
 

            map.container(this.$refs.chartMap);  
            map.draw();
 

        },
        async showChart(){
            
            if(this.chartType != 'map'){
                this.getChartData();
            }else{
                this.getChartMapData()
            }
        },
        async getChartMapData(){
            //this.$nuxt.$loading.start()
           
            let data = await this.$axios.$get(`/cnif/indicators/${this.indicatorSelected.id}/chartMap?dimension_id=${this.dimensionSelected}&frecuency_id=${this.frequencySelected}&year=${this.yearSelected}&filterType=${this.filterType}&filter1=${this.filter1Selected}&filter2=${this.filter2Selected}`)
            
            if(data != null && data.length > 0){
              
                let dataPeruEquiv = this.dataPeruEquiv;

                let datosMap =  data.map(item => { 
                     return {   "name" : item.group, 
                                "value" : parseFloat(item.value),
                                "id": dataPeruEquiv.some((oo) => oo.name  === item.group.toLowerCase()) 
                                                    ? dataPeruEquiv.find(o => {return o.name === item.group.toLowerCase() }).id : "0"
                            } 
                    })
    
                this.getChartMap(datosMap);
            }
            
            //this.$nuxt.$loading.finish()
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
            
        }
    },
    async mounted(){     
         
        //this.indicatorSelected = this.$route.query.ind;
        let lstIndic= await this.$axios.$get(`/cnif/indicators/?id=${this.$route.query.ind}`)
        this.indicatorSelected = lstIndic[0];

        this.dimensionSelected = this.$route.query.dim;
        this.frequencySelected = this.$route.query.freq;
        this.filter1Selected = this.$route.query.f1;
        this.filter2Selected = this.$route.query.f2;
        this.yearSelected = this.$route.query.year;
        this.filterType = this.$route.query.fType;
        this.chartType = this.$route.query.chartType;

        this.showChart();
        
    }

}
</script>