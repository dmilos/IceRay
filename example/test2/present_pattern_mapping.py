#!/usr/bin/env python3

import time
import math
import os
import sys

import IceRayPy
import render


os.system('color')

running_in_visual_studio = "VisualStudioVersion" in os.environ
dll_path = IceRayPy.system.SearchCDLL( P_preferDebug = running_in_visual_studio )
if 0 != len( dll_path ):
    I_dll = IceRayPy.system.LoadCDLL( dll_path )
else:
    print("Can not find DLL")
    time.sleep(200)
    exit()


I_picture ={}
I_picture[ 'width']  = int( 800 )
I_picture['height']  = int( 600 )
I_picture['aspect']  = I_picture['width'] / I_picture['height']
I_picture['watermark'] = ""
I_picture['folder'] = './_out'
I_picture['extension'] = 'png'
I_picture['overwrite'] = False

I_begin = 120
if( 1 < len( sys.argv ) ):
    I_begin = int( sys.argv[1] )
I_step = 361
if( 2 < len( sys.argv ) ):
    I_step = int( sys.argv[2] )
if( 3 < len( sys.argv ) ):
    I_picture[  'width' ] = int( sys.argv[3] )
    I_picture[ 'height' ] = int( I_picture[ 'width'] / I_picture['aspect'] )
if( 4 < len( sys.argv ) ):
    I_picture[ 'height'] = int( sys.argv[4] )

try:
    os.mkdir( "_out" )
except OSError as e:
    pass


I_picture['index'] = 0
I_picture['time']  = 0

I_picture['window'] = {}
I_picture['window']['A'] = {}
I_picture['window']['A']['x'] = 0
I_picture['window']['A']['y'] = 0
I_picture['window']['B'] = {}
I_picture['window']['B']['x'] = I_picture['width']
I_picture['window']['B']['y'] = I_picture['height']

I_scene = {}
I_scene['room']       = 'C-close'
I_scene['camera']     = 'F-persp'
I_scene['geometry']   = 'vacuum'
I_scene['medium']     = 'trans'
I_scene['pigment']    = 'I-ALP'
I_scene['light']      = 'point'
I_scene['decoration'] = 'plate'


import library_room
import library_camera
import library_light
import library_pigment
import library_medium
import library_geometry
import library_decoration
import library_path


I_inventory= {}
I_inventory['room']       = library_room.list
I_inventory['camera']     = library_camera.list
I_inventory['geometry']   = library_geometry.list
I_inventory['medium']     = library_medium.list
I_inventory['pigment']    = library_pigment.list
I_inventory['light']      = library_light.list
I_inventory['decoration'] = library_decoration.list

I_config  = {}
I_config['room']     = {}
I_config['camera']   = {}
I_config['pigment']  = {}
I_config['light']    = {}
I_config['light']['sample']   = 1
I_config['decoration']   = {}
I_config['geometry'] = {}
I_config['composer'] = {}
I_config['composer']['ray-trace']={}
I_config['composer']['ray-trace']['depth'] = 12
I_config['composer']['ray-trace']['trash'] = 1.0/10000.0
I_config['composer']['ray-trace']['next'] = 17000
I_config['composer']['hot'] = {}
I_config['composer']['hot']['x'] = int( I_picture[ 'width'] /2 )
I_config['composer']['hot']['y'] = int( I_picture['height'] /2 )

I_config['camera'][    'eye' ] = library_path.looker( 120.0/360.0 )
I_config['camera'][   'view' ] = IceRayPy.type.math.coord.Scalar3D( 0, 0, 0 )
I_config['camera'][ 'aspect' ] = I_picture['aspect']
I_config['camera'][ 'sample' ] = 1
#I_config['camera']['hfov']   = math.radians( 30 )
#I_config['camera']['vfov']   = math.radians( 30 )
I_config['camera']['height']   = 1.0


geometry_list = [ 'S-torus' ]
pigment_list =[ 'M-o-Cartesian2Torus'  ] #!< 'M-o-Cartesian2Torus', 'M-o-Torus2Cartesian'
for index in range( I_begin, 360, I_step ):
    I_config['camera'][ 'eye' ] = library_path.looker( index/360.0 )
    I_picture['index'] = index
   #I_picture['prefix'] = "%04i"%(index)

    for geometry_item in geometry_list :
        I_scene['geometry'] = geometry_item
        for pigment_item in pigment_list :
            I_scene['pigment']= pigment_item


            render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )

geometry_list = [ 'Q-cylinder']
pigment_list =[ 'M-o-Cartesian2WoodZ' ]
for geometry_item in geometry_list :
    I_scene['geometry']= geometry_item
    for pigment_item in pigment_list :
        I_scene['pigment']= pigment_item
        render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )


geometry_list = [
     'F-box'           ,
     'Q-sphere'        ,
     'Q-cylinder'
 ]
pigment_list =[
      'M-o-Cartesian2WoodX'        ,
      'M-o-Cartesian2WoodY'        ,
      'M-o-Cartesian2WoodZ'        ,
      'M-o-Cartesian2Spherical'    ,
      'M-o-Cylindric2Spherical'    ,
      'M-o-Spherical2Cartesian'    ,
      'M-o-Spherical2Cylindric'
]
for geometry_item in geometry_list :
    I_scene['geometry']= geometry_item
    for pigment_item in pigment_list :
        I_scene['pigment']= pigment_item
        render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )


pigment_list =[ 'M-o-Cartesian2WoodX', 'M-o-Cartesian2WoodY', 'M-o-Cartesian2WoodZ' ]
for geometry_item in geometry_list :
    I_scene['geometry']= geometry_item
    for pigment_item in pigment_list :
        I_scene['pigment']= pigment_item
        render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )


geometry_list = [ 'Q-sphere' ]
pigment_list =[ 'M-o-Cartesian2Fisheye', 'M-o-Cartesian2Tablecloth']
for geometry_item in geometry_list :
    I_scene['geometry']= geometry_item
    for pigment_item in pigment_list :
        I_scene['pigment']= pigment_item
        render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )

geometry_list = [ 'F-box'  ]
pigment_list =[ 'M-o-Cartesian2Package', 'M-o-Spherical2Cartesian', 'M-o-Cylindric2Cartesian', 'M-o-Euclid2Max', 'M-o-Max2Euclid', 'M-o-Cartesian2Cylindric'  ]
for geometry_item in geometry_list :
    I_scene['geometry']= geometry_item
    for pigment_item in pigment_list :
        I_scene['pigment']= pigment_item
        render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )


import os
def prepare_readme():

    I_map={
     'C-close_F-persp_F-box_trans_M-o-Cartesian2Cylindric_point_0120' : 'material_mapping_cartesian2cylindric',
     'C-close_F-persp_F-box_trans_M-o-Cartesian2Package_point_0120'   : 'material_mapping_cartesian2package'   ,
     'C-close_F-persp_F-box_trans_M-o-Cylindric2Cartesian_point_0120' : 'material_mapping_cylindric2cartesian'   ,
     'C-close_F-persp_F-box_trans_M-o-Cylindric2Spherical_point_0120' : 'material_mapping_cylindric2spherical'   ,
     'C-close_F-persp_F-box_trans_M-o-Euclid2Max_point_0120'          : 'material_mapping_euclid2max'   ,
     'C-close_F-persp_F-box_trans_M-o-Max2Euclid_point_0120'          : 'material_mapping_max2euclid'   ,
     'C-close_F-persp_F-box_trans_M-o-Spherical2Cartesian_point_0120' : 'material_mapping_spherical2cartesian'   ,
     'C-close_F-persp_F-box_trans_M-o-Spherical2Cylindric_point_0120' : 'material_mapping_spherical2cylindric'   ,

     'C-close_F-persp_Q-sphere_trans_M-o-Cartesian2Fisheye_point_0120'     : 'material_mapping_cartesian2fisheye'    ,
     'C-close_F-persp_Q-sphere_trans_M-o-Cartesian2Tablecloth_point_0120'  : 'material_mapping_cartesian2tablecloth' ,
     'C-close_F-persp_Q-sphere_trans_M-o-Cartesian2WoodX_point_0120'       : 'material_mapping_cartesian2woodx'      ,
     'C-close_F-persp_Q-sphere_trans_M-o-Cartesian2WoodY_point_0120'       : 'material_mapping_cartesian2woody'      ,
     'C-close_F-persp_Q-cylinder_trans_M-o-Cartesian2WoodZ_point_0120'     : 'material_mapping_cartesian2woodz'      ,
     'C-close_F-persp_S-torus_trans_M-o-Cartesian2Torus_point_0120'        : 'material_mapping_cartesian2torus'      ,
     'C-close_F-persp_Q-sphere_trans_M-o-Cartesian2Spherical_point_0120'   : 'material_mapping_cartesian2spherical'  ,

     'C-close_F-persp_F-box_trans_M-o-Cartesian2WoodX_point_0120' :       'material_mapping_wood-x'  ,
     'C-close_F-persp_F-box_trans_M-o-Cartesian2WoodY_point_0120' :       'material_mapping_wood-y'  ,
     'C-close_F-persp_F-box_trans_M-o-Cartesian2WoodZ_point_0120' :       'material_mapping_wood-z'  ,
    }

    I_ext = I_picture['extension']
    for  source, target in I_map.items()  :
        try:
            I_source = I_picture['folder'] +'/'+ source + '.' + I_ext
            I_target = I_picture['folder'] +'/'+ target + '.' + I_ext
            os.rename( I_source , I_target )
        except OSError as error:
            #print( f"Could not rename file: {error}" )
            print( f"E: \033[92m{I_target}\033[0m <- \033[91m{I_source}\033[0m" )

    pass

prepare_readme()
