<template>
    <div class="nuxt-body">
        <div class="bg-blue-gradient" id="inclusion-financiera">
            <div class="container">
                <UsersMenu />
                <div class="inclusion-f-header-container">
                    <h6 class="subtitle-yellow mb-0">¿Qué incluye el Sistema Nacional de Cuentas Nacionales de Inclusión Financiera (CNIF)?</h6>
                </div>
            </div>
        </div>
        <div class="bg-gray-gradient">
            <div class="container">
                <div class="inclusion-f-header" id="salud-financiera">
                    <img src="/images/mujer-1.png" style="max-width: 100%;">
                    <h1 class="title-xl">inclusión Financiera</h1>
                    <p class="paragraph-small"><b>La inclusión financiera es el acceso y uso de los productos y servicios</b> que ofrece el sector financiero, permitiendo financiar las metas de las personas para lograr alcanzarlas.</p>
                </div>
                <b-collapse id="collapse-1" class="mt-4 mt-lg-5" v-model="collapse1">
                    <div class="banked-clients card-deck pt-0">
                        <b-card class="card-styling info no-border">
                            <img src="/images/icon-interes-prestamo.png">
                            <h3>Acceso</h3>
                            <b-card-text>
                                Es la posibilidad de usar los servicios financieros al alcance de la población.
                            </b-card-text>
                        </b-card>
                        <b-card class="card-styling info no-border">
                            <img src="/images/icon-prestamo.png">
                            <h3>Uso</h3>
                            <b-card-text>
                                Es la continuidad del uso de los servicios financieros para atender las necesidades de las personas.
                            </b-card-text>
                        </b-card>
                    </div> 
                </b-collapse>
                <b-button 
                    variant="link" 
                    @click="collapse1 = !collapse1"
                    class="btn_expand"
                >
                    <div class="btn_expand__line btn_expand__line__1" :class="collapse1 ? 'expanded' : null"></div>
                    <div class="btn_expand__line btn_expand__line__2" :class="collapse1 ? 'expanded' : null"></div>
                </b-button>
                
                <div class="inclusion-f-header" id="salud-financiera">
                    <img src="/images/mujer-2.png" style="max-width: 100%;">
                    <h1 class="title-xl">Salud Financiera</h1>
                    <p class="paragraph-small">Es la <b>capacidad de gestionar el dinero</b> para atender las obligaciones <br> cotidianas actuales y planificar metas financieras a largo plazo, <br>sin poner en riesgo su estabilidad financiera.</p>
                </div>
                <b-collapse id="collapse-2" class="mt-4 mt-lg-5" v-model="collapse2">
                    <b-card class="card-styling info complete">
                        <b-row>
                            <b-col lg="6" class="mb-4">
                                <img src="/images/control-finanzas-diarias.png">
                                <h3>Control sobre las finanzas diarias</h3>
                                <b-card-text>
                                    Es la adecuada distribución del dinero, logrando un equilibrio entre los ingresos y los gastos.
                                </b-card-text>
                            </b-col>
                            <b-col lg="6" class="mb-4">
                                <img src="/images/ahorros.png">
                                <h3>Ahorro</h3>
                                <b-card-text>
                                    Es el dinero destinado como reserva para financiar metas de corto y largo plazo, atender gastos imprevistos y protegerse en la vejez.
                                </b-card-text>
                            </b-col>
                            <b-col lg="6" class="mb-4">
                                <img src="/images/libertad-financiera.png">
                                <h3>Libertad financiera para tomar decisiones</h3>
                                <b-card-text>
                                    Es la capacidad para decidir sobre el uso del dinero en los gastos obligatorios así como los relacionados con el ocio, la diversión y el descanso, sin afectar su estabilidad económica.
                                </b-card-text>
                            </b-col>
                            <b-col lg="6" class="mb-4">
                                <img src="/images/choques-financieros.png">
                                <h3>Capacidad de absorber choques financieros</h3>
                                <b-card-text>
                                    Es la capacidad de afrontar gastos inesperados como accidentes, problemas de salud, entre otros.
                                </b-card-text>
                            </b-col>
                            <b-col lg="6" class="mb-4">
                                <img src="/images/metas-financieras.png">
                                <h3>Cumplimiento de metas financieras</h3>
                                <b-card-text>
                                    Es la posibilidad de cumplir metas que involucran dinero a corto, mediano y largo plazo.
                                </b-card-text>
                            </b-col>
                            <b-col lg="6" class="mb-4">
                                <img src="/images/planificacion-financiera.png">
                                <h3>Planificación financiera</h3>
                                <b-card-text>
                                    Es el proceso de identificar y establecer metas para gestionar el dinero de forma adecuada.
                                </b-card-text>
                            </b-col>
                            <b-col lg="6" class="mb-4">
                                <img src="/images/autonomia-economica.png">
                                <h3>Autonomía y empoderamiento económico</h3>
                                <b-card-text>
                                    Es la posibilidad de generar ingresos y tomar decisiones sobre el manejo de su dinero y activos financieros.
                                </b-card-text>
                            </b-col>
                            <b-col lg="6" class="mb-4">
                                <img src="/images/barrera-genero.png">
                                <h3>Barreras de género</h3>
                                <b-card-text>
                                    Son las limitaciones que enfrentan, mayormente las mujeres, para acceder o usar algún bien o servicio. Pueden ser barreras legales, sociales, administrativas, culturales, entre otros.
                                </b-card-text>
                            </b-col>
                            <b-col lg="6" class="mb-4">
                                <img src="/images/trabajo-y-remuneracion.png">
                                <h3>Trabajo y remuneración</h3>
                                <b-card-text>
                                    Son las actividades humanas, remuneradas o no, que producen bienes o servicios, 
                                    o que satisfacen las necesidades de una comunidad o familias.
                                    La remuneración es el salario que se recibe por los servicios realizados.
                                </b-card-text>
                            </b-col>
                            <b-col lg="6" class="mb-4 align-self-end">
                                <div class="external-link">
                                    <a href="https://scioteca.caf.com/bitstream/handle/123456789/1617/Determinantes_del_bienestar_financiero_evidencia_para_Am%C3%A9rica_Latina.pdf?sequence=8&isAllowed=y" target="_blank">
                                        Los conceptos que incluyen esta parte están basados en: Banco de Desarrollo de América Latina. (2020). <br/>
                                        Determinantes del Bienestar Financiero. Evidencia para América Latina.
                                    </a>
                                </div>
                            </b-col>
                        </b-row>
                    </b-card>
                </b-collapse>
                <b-button 
                    variant="link" 
                    @click="collapse2 = !collapse2"
                    class="btn_expand"
                >
                    <div class="btn_expand__line btn_expand__line__1" :class="collapse2 ? 'expanded' : null"></div>
                    <div class="btn_expand__line btn_expand__line__2" :class="collapse2 ? 'expanded' : null"></div>
                </b-button>
                <div class="inclusion-f-header" id="columnaZoyla">
                    <img src="/images/mujer-3.png" style="max-width: 100%;">
                    <h1 class="title-xl">Contribución</h1>
                    <p class="paragraph-small">La contribución del sector financiero es el <b>aporte de la banca y las entidades financieras para el crecimiento económico del país</b>.</p>
                </div>
                <b-collapse id="collapse-3" class="mt-4 mt-lg-5" v-model="collapse3">
                    <b-card class="card-styling info complete">
                        <b-row>
                            <b-col md="6" class="mb-4">
                                <img src="/images/empleo.png">
                                <h3>Empleo</h3>
                                <b-card-text>
                                    Se refiere a las personas que trabajan en el sector financiero.
                                </b-card-text>
                            </b-col>
                            <b-col md="6" class="mb-4">
                                <img src="/images/produccion.png">
                                <h3>Producción</h3>
                                <b-card-text>
                                    Se refiere al aporte del sector financiero al PBI mediante los bienes y servicios que ofrece.
                                </b-card-text>
                            </b-col>
                            <b-col md="6" class="mb-4">
                                <img src="/images/recaudacion-fiscal.png">
                                <h3>Recaudación fiscal</h3>
                                <b-card-text>
                                    Son los tributos recaudados por la intermediación financiera.
                                </b-card-text>
                            </b-col>
                            <b-col md="6" class="mb-4">
                                <img src="/images/reduccion-desigualdad.png">
                                <h3>Reducción de desigualdades</h3>
                                <b-card-text>
                                    Se refiere al aporte del sector financiero en la reducción de brechas sociales mediante los servicios y productos financieros.
                                </b-card-text>
                            </b-col>
                        </b-row>
                    </b-card>
                </b-collapse>
                <b-button 
                    variant="link" 
                    @click="collapse3 = !collapse3"
                    class="btn_expand"
                >
                    <div class="btn_expand__line btn_expand__line__1" :class="collapse3 ? 'expanded' : null"></div>
                    <div class="btn_expand__line btn_expand__line__2" :class="collapse3 ? 'expanded' : null"></div>
                </b-button>
            </div>
        </div>
		<whatsapp v-if="otherPages[0].wsp_number && otherPages[0].show_wsp_number" :url="otherPages[0].wsp_number"></whatsapp>
    </div>
</template>

<script>
import UsersMenu from '@/components/Globals/UsersMenu.vue'
import Whatsapp from '~/components/Globals/whatsapp.vue'
export default {
    components:{
        UsersMenu,
        Whatsapp
    },
    data() {
      return {
        zoila_articles_offset:0,
        zoila_articles_limit:3,
        zoyla_articles_data:[], 
        zoila_articles_url: `/zoyla/articles/?offset=${this.zoila_articles_offset}&limit=${this.zoila_articles_limit}`,
        collapse1: false,
        collapse2: false,
        collapse3: false,
        collapse4: false,
      }
    },
    async asyncData({ $axios }) {
        const otherPages = await $axios.$get(`/other-pages/`)  
    return { otherPages }
    },
    async mounted(){     
       
       this.getZoilaArticles(this.zoila_articles_url);
        
   },
   methods:{
       async getZoilaArticles(urlPage){     
           this.$nextTick(() => {
               this.$nuxt.$loading.start()
           })
          
           this.isEmpty = false;         
            
           var data_articles =   await this.$axios.$get(urlPage)

           this.zoyla_articles_data = this.zoyla_articles_data.concat(data_articles.results);
           this.isEmpty = (this.zoyla_articles_data.length == 0) ? true : false
           this.zoila_articles_url = data_articles.next
           this.$nuxt.$loading.finish()
       },
   }
}
</script>

<style lang="scss">
    .inclusion-f-header-container {
        max-width: 753px;
        margin: auto;
        @media screen and (min-width:601px)  and (max-width:900px) {
            max-width: 550px;
        }
        @media screen and (max-width:600px) {
            .banked-clients {
                padding-top: 1rem;
                gap: 1rem;
                display: flex;
                flex-direction: column;
            }
        }
    }
    .inclusion-f-header {
        position: relative;
        padding-top: 2rem;
        padding-bottom: 1rem;
        text-align: center;
        max-width: 650px;
        margin: auto;
        .title-xl {
            margin-top: 1rem;
        }
        p {
            font-weight: 500;
        }
    }
    .btn_expand {
        width: 55px;
        height:55px;
        border: 3px solid currentColor;
        border-radius: 50%;
        display: flex;
        justify-content:center;
        align-items:center;
        position: relative;
        margin: 2rem auto;
        color: #001D87;
        &__line {
            width: 4px;
            border-radius: 5px;
            height: 50%;
            background-color: currentColor;
            position:absolute;
            transition: .3s;
            &__1 {
                transform : rotate(-90deg);
                &.expanded {
                    transform : rotate(90deg);
                }
            }
            &__2 {
                &.expanded {
                    transform : rotate(90deg);
                }
            }
        }
    }
    .external-link {
        border-radius: 60px 5px;
        border: 2px solid #5BB3F3;
        padding: 40px 26px;
        a {
            color: #001D87;
            text-decoration: underline;
            font-family: 'Barlow';
            font-size: 12px;
            line-height: 1.4;
            text-align: center;
            display: block;
            font-weight: 600;
        }
    }
</style>