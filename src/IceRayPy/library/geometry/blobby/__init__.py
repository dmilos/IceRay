#print( '<' + __name__ + ' name=\'' +   __file__ + '\'>' )

import IceRayPy
import math
Coord3D = IceRayPy.type.math.coord.Scalar3D

def SoloU( P_dll, P_config = None ):
    result = IceRayPy.core.geometry.blobby.System( P_dll )
    s = IceRayPy.core.geometry.blobby.element.USphere( P_dll )
    s.core( 0.5 )
    result.push( s )

    return result


def SoloF( P_dll, P_config = None ):
    I_center = Coord3D( 0, 0, 0 )
    I_radius    = 0.5
    I_influence = 1.0
    if( None != P_config ):
        if( 'center' in P_config ):
            I_center = P_config['center']
        if( 'radius' in P_config ):
            I_radius = P_config['radius']
        if( 'influence' in P_config ):
            I_influence = P_config['influence']

    result = IceRayPy.core.geometry.blobby.System( P_dll )
    s = IceRayPy.core.geometry.blobby.element.Sphere( P_dll )
    s.center( I_center )
    s.radius( I_radius )
    s.influence( I_influence )
    result.push( s )

    return result


def Pair( P_dll, P_config = None ):
    I_distance = 0.5
    I_radius = 0.35
    I_influence = 0.85
    if( None != P_config ):
        if( 'distance' in P_config ):
            I_distance = P_config['distance']
        if( 'radius' in P_config ):
            I_radius = P_config['radius']
        if( 'influence' in P_config ):
            I_influence = P_config['influence']

    result = IceRayPy.core.geometry.blobby.System( P_dll )
    s = IceRayPy.core.geometry.blobby.element.Sphere( P_dll )
    s.center( Coord3D(-I_distance,0,0))
    s.radius( I_radius )
    s.influence( I_influence )
    result.push( s )
    s = IceRayPy.core.geometry.blobby.element.Sphere( P_dll )
    s.center( Coord3D(+I_distance,0,0))
    s.radius( I_radius )
    s.influence( I_influence )
    result.push( s )

    return result


def Triangle( P_dll, P_config = None ):
    I_distance  = 0.5
    I_radius    = 0.3
    I_influence = 0.8125

    if( None != P_config ):
        if( 'distance' in P_config ):
            I_distance = P_config['distance']
        if( 'radius' in P_config ):
            I_radius = P_config['radius']
        if( 'influence' in P_config ):
            I_influence = P_config['influence']

    result = IceRayPy.core.geometry.blobby.System( P_dll )
    s = IceRayPy.core.geometry.blobby.element.Sphere( P_dll )
    s.center( Coord3D(-I_distance,0,0  -(2*I_distance)*(math.sqrt(3.0)/2.0) * (1.0/3.0) ) )
    s.radius( I_radius )
    s.influence( I_influence )
    result.push( s )

    s = IceRayPy.core.geometry.blobby.element.Sphere( P_dll )
    s.center( Coord3D(+I_distance,0, -(2*I_distance)*(math.sqrt(3.0)/2.0) * (1.0/3.0) ) )
    s.radius( I_radius )
    s.influence( I_influence )
    result.push( s )

    s = IceRayPy.core.geometry.blobby.element.Sphere( P_dll )
    s.center( Coord3D(0,0, +(2*I_distance)*(math.sqrt(3.0)/2.0) * (2.0/3.0) ) )
    s.radius( I_radius )
    s.influence( I_influence )
    result.push( s )

    return result


def Tetra( P_dll, P_config = None ):
    I_distance  = 0.5
    I_radius    = 167/360.0
    I_influence = 2*201/360.0

    if( None != P_config ):
        if( 'distance' in P_config ):
            I_distance = P_config['distance']
        if( 'radius' in P_config ):
            I_radius = P_config['radius']
        if( 'influence' in P_config ):
            I_influence = P_config['influence']

    result = IceRayPy.core.geometry.blobby.System( P_dll )

    s = IceRayPy.core.geometry.blobby.element.Sphere( P_dll )
    s.center( Coord3D( I_distance,I_distance,I_distance))
    s.radius( I_radius )
    s.influence( I_influence )
    result.push( s )

    s = IceRayPy.core.geometry.blobby.element.Sphere( P_dll )
    s.center( Coord3D(I_distance,-I_distance,-I_distance))
    s.radius( I_radius )
    s.influence( I_influence )
    result.push( s )

    s = IceRayPy.core.geometry.blobby.element.Sphere( P_dll )
    s.center( Coord3D(-I_distance,I_distance,-I_distance))
    s.radius( I_radius )
    s.influence( I_influence )
    result.push( s )

    s = IceRayPy.core.geometry.blobby.element.Sphere( P_dll )
    s.center( Coord3D(-I_distance,-I_distance,I_distance))
    s.radius( I_radius )
    s.influence( I_influence )
    result.push( s )

    return result


def Hexa( P_dll, P_config = None ):
    I_distance  = 0.5
    I_radius    = 0.3
    I_influence = 0.5

    if( None != P_config ):
        if( 'distance' in P_config ):
            I_distance = P_config['distance']
        if( 'radius' in P_config ):
            I_radius = P_config['radius']
        if( 'influence' in P_config ):
            I_influence = P_config['influence']

    result = IceRayPy.core.geometry.blobby.System( P_dll )

    s = IceRayPy.core.geometry.blobby.element.Sphere( P_dll )
    s.center( Coord3D(-I_distance,-0,-0))
    s.radius( I_radius )
    s.influence( I_influence )
    result.push( s )

    s = IceRayPy.core.geometry.blobby.element.Sphere( P_dll )
    s.center( Coord3D(+I_distance,-0,+0))
    s.radius( I_radius )
    s.influence( I_influence )
    result.push( s )

    s = IceRayPy.core.geometry.blobby.element.Sphere( P_dll )
    s.center( Coord3D(-0,-I_distance,-0))
    s.radius( I_radius )
    s.influence( I_influence )
    result.push( s )

    s = IceRayPy.core.geometry.blobby.element.Sphere( P_dll )
    s.center( Coord3D(-0,+I_distance,-0))
    s.radius( I_radius )
    s.influence( I_influence )
    result.push( s )

    s = IceRayPy.core.geometry.blobby.element.Sphere( P_dll )
    s.center( Coord3D(-0,-0,-I_distance))
    s.radius( I_radius )
    s.influence( I_influence )
    result.push( s )

    s = IceRayPy.core.geometry.blobby.element.Sphere( P_dll )
    s.center( Coord3D(-0,-0,+I_distance))
    s.radius( I_radius )
    s.influence( I_influence )
    result.push( s )

    return result


def Cube( P_dll, P_config = None ):
    I_distance  = 0.5
    I_radius    = 0.375
    I_influence = 270/360

    if( None != P_config ):
        if( 'distance' in P_config ):
            I_distance = P_config['distance']
        if( 'radius' in P_config ):
            I_radius = P_config['radius']
        if( 'influence' in P_config ):
            I_influence = P_config['influence']

    result = IceRayPy.core.geometry.blobby.System( P_dll )

    for z in range( -1, 2, 2 ):
        for y in range( -1, 2, 2 ):
            for x in range( -1, 2, 2 ):
                s = IceRayPy.core.geometry.blobby.element.Sphere( P_dll )
                s.center( Coord3D(  I_distance*x,  I_distance*y,  I_distance*z ) )
                s.radius( I_radius )
                s.influence( I_influence )
                result.push( s )

    return result


def CylinderSphere( P_dll, P_config = None ):

    I_distance = 0.5
    I_coreS = 0.2
    I_coreC = 95/360.0
    I_influence = 1
    if( None != P_config ):
        if( 'radius-cylinder' in P_config ):
            I_coreC = P_config[ 'radius-cylinder' ]
        if( 'radius-sphere' in P_config ):
            I_coreS = P_config[ 'radius-sphere' ]
        if( 'distance' in P_config ):
            I_distance = P_config[ 'distance' ]
        if( 'influence' in P_config ):
            I_influence = P_config[ 'influence' ]

    result = IceRayPy.core.geometry.blobby.System( P_dll )

    c = IceRayPy.core.geometry.blobby.element.UCylinderZ( P_dll )
    c.core( I_coreC )
    c.radius( I_coreC )
    c.top( 0.8 )
    c.bottom( -0.8 )
    result.push( c )

    s = IceRayPy.core.geometry.blobby.element.Sphere( P_dll )
    s.center( Coord3D( 1.0, 0.0, 0.0 ) )
    s.radius( I_coreS )
    s.influence( I_influence )
    result.push( s )

    return result


def AffineTwo( P_dll, P_config = None ):
    result = IceRayPy.core.geometry.blobby.System( P_dll )

    I_radius = 0.6
    I_scale  = 0.25
    I_move = 0.4

    if( None != P_config ):
        if( 'move' in P_config ):
            I_move = P_config['move']
        if( 'radius' in P_config ):
            I_radius = P_config['radius']
        if( 'scale' in P_config ):
            I_scale = P_config['scale']

    s = IceRayPy.core.geometry.blobby.element.USphere( P_dll )
    s.radius( I_radius )
    a = IceRayPy.core.geometry.blobby.element.Affine( P_dll )
    a.child( s );
    a.move( Coord3D( -I_move, 0, 0 )  )
    a.scaleV( Coord3D( 1, 1, I_scale )  )
    result.push( a )

    s = IceRayPy.core.geometry.blobby.element.USphere( P_dll )
    s.radius( I_radius )
    a = IceRayPy.core.geometry.blobby.element.Affine( P_dll )
    a.child( s );
    a.move( Coord3D( +I_move, 0, 0 ) )
    a.scaleV( Coord3D( 1, I_scale, 1 ) )
    result.push( a )

    return result


def AffineUSphere( P_dll, P_config = None ):
    result = IceRayPy.core.geometry.blobby.System( P_dll )

    I_radius = 0.5
    I_scaleBig  = 1
    I_scaleSmall  = 0.4
    I_move = 0.5

    if( None != P_config ):
        if( 'radius' in P_config ):
            I_radius = P_config['radius']
        if( 'move' in P_config ):
            I_move = P_config['move']

    if( None != P_config ):
        if( 'radius' in P_config ):
            I_radius = P_config['radius']
        if( 'core' in P_config ):
            I_core = P_config['core']
        if( 'scale-small' in P_config ):
            I_scaleSmall = P_config['scale-small']
        if( 'scale-big' in P_config ):
            I_scaleBig = P_config['scale-big']

    s = IceRayPy.core.geometry.blobby.element.USphere( P_dll )
    s.radius( I_radius )
    a = IceRayPy.core.geometry.blobby.element.Affine( P_dll )
    a.child( s );
    a.scaleV( Coord3D( I_scaleBig, I_scaleBig,  I_scaleSmall )  )
    a.move( Coord3D( -I_move, -I_move, -I_move )  )
    result.push( a )

    s = IceRayPy.core.geometry.blobby.element.USphere( P_dll )
    s.radius( I_radius )
    a = IceRayPy.core.geometry.blobby.element.Affine( P_dll )
    a.child( s );
    a.scaleV( Coord3D( I_scaleBig, I_scaleSmall, I_scaleBig )  )
    a.move( Coord3D( +I_move, -I_move, -I_move )  )
    result.push( a )

    s = IceRayPy.core.geometry.blobby.element.USphere( P_dll )
    s.radius( I_radius )
    a = IceRayPy.core.geometry.blobby.element.Affine( P_dll )
    a.child( s );
    a.scaleV( Coord3D( I_scaleSmall, I_scaleBig, I_scaleBig )  )
    a.move( Coord3D( +I_move, -I_move, +I_move )  )
    result.push( a )

    s = IceRayPy.core.geometry.blobby.element.USphere( P_dll )
    s.radius( I_radius )
    a = IceRayPy.core.geometry.blobby.element.Affine( P_dll )
    a.child( s );
    a.scaleV( Coord3D( I_scaleBig, I_scaleBig, I_scaleSmall )  )
    a.move( Coord3D( +I_move, +I_move, +I_move )  )
    result.push( a )

    s = IceRayPy.core.geometry.blobby.element.USphere( P_dll )
    s.radius( I_radius )
    a = IceRayPy.core.geometry.blobby.element.Affine( P_dll )
    a.child( s );
    a.scaleV( Coord3D( I_scaleBig, I_scaleSmall, I_scaleBig )  )
    a.move( Coord3D( -I_move, +I_move, +I_move )  )
    result.push( a )

    s = IceRayPy.core.geometry.blobby.element.USphere( P_dll )
    s.radius( I_radius )
    a = IceRayPy.core.geometry.blobby.element.Affine( P_dll )
    a.child( s );
    a.scaleV( Coord3D( I_scaleSmall, I_scaleBig, I_scaleBig )  )
    a.move( Coord3D( -I_move, +I_move, -I_move )  )
    result.push( a )

    return result



def CrossTwo( P_dll, P_config = None ):
    result = IceRayPy.core.geometry.blobby.System( P_dll )

    I_influence = 320.0/360.0
    I_move = 0.5
    I_core = 105.0/360.0
    I_size = 1.0

    if( None != P_config ):
         if( 'influence' in P_config ):
            I_influence = P_config[ 'influence' ]
         if( 'move' in P_config ):
            I_move = P_config['move']
         if( 'core' in P_config ):
            I_core = P_config['core']
         if( 'size' in P_config ):
            I_size = P_config['size']

    c = IceRayPy.core.geometry.blobby.element.UCylinderZ( P_dll )
    c.core( I_core )
    c.radius( I_core )
    c.top( I_size )
    c.bottom( -I_size )
    a = IceRayPy.core.geometry.blobby.element.Affine( P_dll )
    a.child( c );
    a.scaleV( Coord3D( I_influence, I_influence, 1.0 )  )
    a.move( Coord3D( -I_move, 0, 0 )  )
    result.push( a )

    c = IceRayPy.core.geometry.blobby.element.UCylinderZ( P_dll )
    c.core( I_core )
    c.radius( I_core )
    c.top( I_size )
    c.bottom( -I_size )
    a = IceRayPy.core.geometry.blobby.element.Affine( P_dll )
    a.child( c );
    a.scaleV( Coord3D( I_influence, I_influence, 1.0 )  )
    a.rotateX( math.pi/2 )
    a.move( Coord3D( +I_move, 0, 0 )  )
    result.push( a )

    return result


def CrossThree( P_dll, P_config = None ):
    result = IceRayPy.core.geometry.blobby.System( P_dll )

    I_influence = 2*(1 - (math.sqrt(5)-1)/2)
    I_move = 1 - (math.sqrt(5)-1)/2
    I_core = (math.sqrt(5)-1)/2/2
    I_size = 1

    if( None != P_config ):
         if( 'influence' in P_config ):
            I_influence = P_config[ 'influence' ]
         if( 'move' in P_config ):
            I_move = P_config['move']
         if( 'core' in P_config ):
            I_core = P_config['core']

    c = IceRayPy.core.geometry.blobby.element.UCylinderZ( P_dll )
    c.core( I_core )
    c.radius( I_core )
    c.top( I_size )
    c.bottom( -I_size )
    z = IceRayPy.core.geometry.blobby.element.Affine( P_dll )
    z.child( c );
    z.scaleV( Coord3D( I_influence, I_influence, 1.0 )  )
    z.move( Coord3D( -I_move, -I_move, 0 )  )
    result.push( z )

    c = IceRayPy.core.geometry.blobby.element.UCylinderZ( P_dll )
    c.core( I_core )
    c.radius( I_core )
    c.top( I_size )
    c.bottom( -I_size )
    y = IceRayPy.core.geometry.blobby.element.Affine( P_dll )
    y.child( c );
    y.scaleV( Coord3D( I_influence, I_influence, 1.0 )  )
    y.rotateX( math.pi/2 )
    y.move( Coord3D( +I_move, 0, +I_move )  )
    result.push( y )

    c = IceRayPy.core.geometry.blobby.element.UCylinderZ( P_dll )
    c.core( I_core )
    c.radius( I_core )
    c.top( I_size )
    c.bottom( -I_size )
    x = IceRayPy.core.geometry.blobby.element.Affine( P_dll )
    x.child( c );
    x.scaleV( Coord3D( I_influence, I_influence, 1.0 )  )
    x.rotateY( math.pi/2 )
    x.move( Coord3D( 0, +I_move, -I_move )  )
    result.push( x )

    return result

def Droplet( P_dll, P_config = None ):
    result = IceRayPy.core.geometry.blobby.System( P_dll )

    I_core = 20/360.0
    I_move = 0.75
    I_influence = 1.11111111 

    I_level  = 1-(math.sqrt(5)-1)/2


    if( None != P_config ):
        if( 'move' in P_config ):
            I_move = P_config['move']
        if( 'radius' in P_config ):
            I_core = P_config['radius']
        if( 'core' in P_config ):
            I_core = P_config['core']
        if( 'level' in P_config ):
            I_level = P_config['level']
        if( 'influence' in P_config ):
            I_influence = P_config['influence']

    s = IceRayPy.core.geometry.blobby.element.Sphere( P_dll )
    s.center( Coord3D( 0.0, 0.0, I_move ) )
    s.radius( I_core )
    s.influence( I_influence )
    result.push( s )

    w = IceRayPy.core.geometry.blobby.element.WatterZ( P_dll )
    w.level( I_level )

    z = IceRayPy.core.geometry.blobby.element.Affine( P_dll )
    z.child( w );
    z.scaleV( Coord3D( 1, 1, 2.0 )  )
    z.move( Coord3D( 0,0, -1 )  )
    result.push( z )

    return result


#print( '</' + __name__ + ' name=\'' +   __file__ + '>' )
