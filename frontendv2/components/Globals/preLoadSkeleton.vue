<template>
  <div>
      <template v-if="viewSection == 'home'">
          <div class="container">
            <b-col cols="12" class="mt-3">
                <b-skeleton-img no-aspect height="500px"></b-skeleton-img>
            </b-col>
            <b-row class="mt-4">
                <b-col class="d-block" cols="12" md="4">
                    <b-skeleton-img></b-skeleton-img>
                </b-col>
                <b-col cols="4" class="d-none d-sm-block">
                    <b-skeleton-img></b-skeleton-img>
                </b-col>
                <b-col cols="4" class="d-none d-sm-block">
                    <b-skeleton-img></b-skeleton-img>
                </b-col>
            </b-row>
            <b-col cols="12" md="5" class="mt-5 d-flex justify-content-center">
                <b-skeleton-img no-aspect height="450px"></b-skeleton-img>
            </b-col>

             <b-row class="mt-4">
                <b-col cols="12" md="6">
                    <b-skeleton-img></b-skeleton-img>
                </b-col>
                <b-col cols="12" md="6">
                    <b-skeleton-img></b-skeleton-img>
                </b-col>               
            </b-row>
          </div>
      </template>
  </div>
</template>

<script>
export default {
props:{
    viewSection:String
}
}
</script>

<style>

</style>