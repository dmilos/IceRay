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
I_picture['overwrite'] = True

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
I_scene['geometry']   = 'Q-sphere' # + cookie + torus ??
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
I_config['composer']['hot'] = {}
I_config['composer']['hot']['x'] = 400
I_config['composer']['hot']['y'] = 300

I_config['camera'][    'eye' ] = library_path.looker( 120.0/360.0 )
I_config['camera'][   'view' ] = IceRayPy.type.math.coord.Scalar3D( 0, 0, 0 )
I_config['camera'][ 'aspect' ] = I_picture['aspect']
I_config['camera'][ 'sample' ] = 1
#I_config['camera']['hfov']   = math.radians( 90 )
#I_config['camera']['vfov']   = math.radians( 90 )
I_config['camera']['height']   = 1.0

pigment_list =[
      'I-ALP'           ,
      'I-ambient'       ,
      'I-diffusive'     ,
      'I-AsDiffuse'     ,
      'I-AsSpecular'    ,
      'I-AS'            ,
      'I-beckmann-iso'  ,
      'I-Blinn'         ,
      'I-Burley-diff'   ,
      'I-Burley-spec'   ,
      'I-gaussian'      ,
      'I-HsLambert'     ,
      'I-HsPhong'       ,
      'I-Lambert'       ,
      'I-ONf29'         ,
      'I-ONf30'         ,
      'I-ONYFP'         ,
      'I-ONYFQ'         ,
      'I-ONJvO'         ,
      'I-Phong'         ,
      'I-WardApprox'    ,
      'I-WardIsotropic' ,
      'I-WardReal'      ,
      'I-CT'
]


geometry_list = [
      'Q-sphere'
     # 'F-box'
 ]

I_picture['prefix'] = ''

for index in range( I_begin, 360, I_step ):
    I_config['camera'][ 'eye' ] = library_path.looker( index/360.0 )
    I_picture['index'] = index
   #I_picture['prefix'] = "%04i"%(index)
    for geometry_item in geometry_list :
        I_scene['geometry']= geometry_item
        for pigment_item in pigment_list :
            I_scene['pigment']= pigment_item
            I_picture['watermark'] = pigment_item
            for index in range( 0, 1, 1 ):
                #I_config['pigment']['coefficient'] = index /100;
                render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )


import os
def prepare_readme():

    I_map={
        'C-close_F-persp_Q-sphere_trans_I-ALP_point_0120'            : 'material_illumination_alp' ,
        'C-close_F-persp_Q-sphere_trans_I-ambient_point_0120'        : 'material_illumination_ambient' ,
        'C-close_F-persp_Q-sphere_trans_I-AS_point_0120'             : 'material_illumination_as' ,
        'C-close_F-persp_Q-sphere_trans_I-diffusive_point_0120'      : 'material_illumination_diffusive' ,
        'C-close_F-persp_Q-sphere_trans_I-AsDiffuse_point_0120'      : 'material_illumination_asdiffuse' ,
        'C-close_F-persp_Q-sphere_trans_I-AsSpecular_point_0120'     : 'material_illumination_asspecular' ,
        'C-close_F-persp_Q-sphere_trans_I-beckmann-iso_point_0120'   : 'material_illumination_beckmann' ,
        'C-close_F-persp_Q-sphere_trans_I-Blinn_point_0120'          : 'material_illumination_blinn' ,
        'C-close_F-persp_Q-sphere_trans_I-Burley-diff_point_0120'    : 'material_illumination_burley-diff' ,
        'C-close_F-persp_Q-sphere_trans_I-Burley-spec_point_0120'    : 'material_illumination_burley-spec' ,
        'C-close_F-persp_Q-sphere_trans_I-CT_point_0120'             : 'material_illumination_ct' ,
        'C-close_F-persp_Q-sphere_trans_I-gaussian_point_0120'       : 'material_illumination_gaussian' ,
        'C-close_F-persp_Q-sphere_trans_I-HsLambert_point_0120'      : 'material_illumination_hslambert' ,
        'C-close_F-persp_Q-sphere_trans_I-HsPhong_point_0120'        : 'material_illumination_hsphong' ,
        'C-close_F-persp_Q-sphere_trans_I-Lambert_point_0120'        : 'material_illumination_lambert' ,
        'C-close_F-persp_Q-sphere_trans_I-ONf29_point_0120'          : 'material_illumination_ONf29' ,
        'C-close_F-persp_Q-sphere_trans_I-ONf30_point_0120'          : 'material_illumination_onf30' ,
        'C-close_F-persp_Q-sphere_trans_I-ONJvO_point_0120'          : 'material_illumination_onjvo' ,
        'C-close_F-persp_Q-sphere_trans_I-ONYFP_point_0120'          : 'material_illumination_onyfp' ,
        'C-close_F-persp_Q-sphere_trans_I-ONYFQ_point_0120'          : 'material_illumination_onyfq' ,
        'C-close_F-persp_Q-sphere_trans_I-Phong_point_0120'          : 'material_illumination_phong' ,
        'C-close_F-persp_Q-sphere_trans_I-WardApprox_point_0120'     : 'material_illumination_wardapprox' ,
        'C-close_F-persp_Q-sphere_trans_I-WardIsotropic_point_0120'  : 'material_illumination_wardisotropic' ,
        'C-close_F-persp_Q-sphere_trans_I-WardReal_point_0120'       : 'material_illumination_wardreal' 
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


##debug
#I_scene['geometry']=  'F-plane'


#
#for index in range( 0, 3, 4 ):
#    I_picture['index'] = index
#    #I_config['pigment']['specular']  = IceRayPy.type.color.RGB(1, 0.1, 0.01)
#    #I_config['pigment']['roughness'] = 0.3
#    #I_config['pigment']['gamma']     = 2
#    #I_config['pigment']['F0']        = 0.1
#
#    t = index / 360.0
#    I_picture['time'] = t
#    I_picture['index'] = index
#    [x,y,height] = library_path.list['circle']( t, {'height':2} )
#    I_config['camera'][ 'eye']   = IceRayPy.type.math.coord.Scalar3D( 0, -2,  3 )
#    I_config['camera']['view']   = IceRayPy.type.math.coord.Scalar3D(  0, 0, +1 )
#
#    I_scene['pigment']    = 'I-TR-ani'
#    render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )

#I_config['pigment']['diffuse']  = IceRayPy.type.color.RGB( 3.5, 2.5, 1.5 )
#I_config['pigment']['specular']  = IceRayPy.type.color.RGB( 0.5, 0.5, 0.5 )

#for u in [10,1000, 10000]:
#    for v in [100,1000, 10000]:
#
#        I_picture['prefix'] = 'u'+str(u)+ "_v" + str(v)
#
#        I_picture['index'] = 0
#        I_config['pigment']['roughnessX']        = 30
#        I_config['pigment']['roughnessY']        = 30
#
#        I_scene['pigment']    = 'I-TR-ani'
#        render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )
#        break
#    break
