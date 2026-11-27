import ctypes

import IceRayPy

AddressOf = ctypes.addressof
Scalar = IceRayPy.type.basic.Scalar
Coord3D = IceRayPy.type.math.coord.Scalar3D
Affine3D = IceRayPy.type.math.affine.Scalar3D

class USphere:
    def __init__( self, P_dll, P_core = None ):
        self.m_cargo = {}
        self.m_cargo['dll'] = P_dll
        self.m_cargo['this'] = self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_USphere0()

        #if None != P_core:
        #    self.core( P_core )
        #    return

    def __del__( self ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Release( self.m_cargo['this'] )

    def core( self, P_radius ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_USphere_Core( self.m_cargo['this'], Scalar( P_radius) )

    def radius( self, P_radius ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_USphere_Core( self.m_cargo['this'], Scalar( P_radius) )

class Sphere:
    def __init__( self, P_dll, P_center = None, P_radius = None, P_influence = None ):
        self.m_cargo = {}
        self.m_cargo['dll'] = P_dll
        self.m_cargo['this'] = self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Sphere0()

        #if None != P_center:
        #    self.center( P_center )
        #
        #if None != P_radius:
        #    self.radius( P_radius )
        #    return

    def __del__( self ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Release( self.m_cargo['this'] )

    def center( self, P_center ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Sphere_Center( self.m_cargo['this'], AddressOf( P_center ) )

    def radius( self, P_radius ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Sphere_Radius( self.m_cargo['this'], Scalar( P_radius) )

    def influence( self, P_radius ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Sphere_Influence( self.m_cargo['this'], Scalar( P_radius) )

class UCylinderZ:
    def __init__( self, P_dll, P_radius = None ):
        self.m_cargo = {}
        self.m_cargo['dll'] = P_dll
        self.m_cargo['this'] = self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_UCylinderZ0()

        # TODOif None != P_radius:
        # TODO    self.m_cargo['this'] = IceRayC_Geometry_Blobby_Element_Cylinder_Radius( P_radius )
        # TODO    return

    def __del__( self ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Release( self.m_cargo['this'] )

    def core( self, P_core ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_UCylinderZ_Core( self.m_cargo['this'], Scalar( P_core ) )

    def radius( self, P_radius ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_UCylinderZ_Core( self.m_cargo['this'], Scalar( P_radius ) )
        
    def bottom( self, P_core ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_UCylinderZ_Bottom( self.m_cargo['this'], Scalar( P_core ) )
        
    def top( self, P_core ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_UCylinderZ_Top( self.m_cargo['this'], Scalar( P_core ) )

class WatterZ:
    def __init__( self, P_dll, P_center = None , P_radius = None ):
        self.m_cargo = {}
        self.m_cargo['dll'] = P_dll
        self.m_cargo['this'] = self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Cylinder0()

        # TODOif None != P_center:
        # TODO    self.m_cargo['dll'].IceRayC_Geometry_Cylinder_Center()
        # TODO
        # TODOif None != P_radius:
        # TODO    self.m_cargo['this'] = IceRayC_Geometry_Cylinder_Radius( P_radius )
        # TODO    return

    def __del__( self ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Release( self.m_cargo['this'] )

    def bottom( self, P_bottom ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Cylinder_Bottom( self.m_cargo['this'], P_bottom )

    def level( self, P_level ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Cylinder_Core( self.m_cargo['this'], Scalar( ( P_level ) ) )

class Vacuum:
    def __init__( self, P_dll, P_center = None , P_radius = None ):
        self.m_cargo = {}
        self.m_cargo['dll'] = P_dll
        self.m_cargo['this'] = self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Vacuum0()

        # TODOif None != P_center:
        # TODO    self.m_cargo['dll'].IceRayC_Geometry_Vacuum_Center()
        # TODO
        # TODOif None != P_radius:
        # TODO    self.m_cargo['this'] = IceRayC_Geometry_Vacuum_Radius( P_radius )
        # TODO    return

    def __del__( self ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Release( self.m_cargo['this'] )

    def lo( self, P_bottom ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Vacuum_Lo( self.m_cargo['this'], P_bottom )

    def hi( self, P_top ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Vacuum_Hi( self.m_cargo['this'], P_top )

class Affine:
    def __init__( self, P_dll, P_center = None , P_radius = None ):
        self.m_cargo = {}
        self.m_cargo['dll'] = P_dll
        self.m_cargo['this'] = self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Affine0()

    def __del__( self ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Release( self.m_cargo['this'] )

    def child(self):
        return self.m_cargo['child'];

    def child( self, P_child ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Affine_Child( self.m_cargo['this'], P_child.m_cargo['this'] )
        self.m_cargo['child'] = P_child

    def toWorldSet( self, P_2world: Affine3D ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Affine_2World_Set( self.m_cargo['this'], AddressOf( P_2world ) )
        return True

    def toWorldGet( self ):
        result = Affine3D()
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Affine_2World_Get( self.m_cargo['this'], AddressOf( result ) )
        return result

    def toLocalGet( self ):
        result = Affine3D()
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Affine_2Local_Get( self.m_cargo['this'], AddressOf( result ) )
        return result

    def toLocalSet( self, P_2local: Affine3D ):
        return self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Affine_2Local_Set( self.m_cargo['this'], AddressOf( P_2local ) )

    def move( self, P_move : Coord3D ):
        I_2world = self.toWorldGet()
        I_move = IceRayPy.type.math.affine.move3D( self.m_cargo['dll'], P_move )
        I_result = IceRayPy.type.math.affine.compose3D( self.m_cargo['dll'], I_move, I_2world )
        self.toWorldSet( I_result )
        return True

    def scaleV(self, P_scaleV : Coord3D ):
        I_2world = self.toWorldGet()
        I_move = IceRayPy.type.math.affine.scaleV( self.m_cargo['dll'], P_scaleV )
        I_result = IceRayPy.type.math.affine.compose3D( self.m_cargo['dll'], I_move, I_2world )
        self.toWorldSet( I_result )
        return

    def rotateX( self, P_angle ):
        I_2world = self.toWorldGet()
        I_move = IceRayPy.type.math.affine.rotateX( self.m_cargo['dll'], P_angle )
        I_result = IceRayPy.type.math.affine.compose3D( self.m_cargo['dll'], I_move, I_2world )
        self.toWorldSet( I_result )
        return True
 
    def rotateY( self, P_angle ):
        I_2world = self.toWorldGet()
        I_move = IceRayPy.type.math.affine.rotateY( self.m_cargo['dll'], P_angle )
        I_result = IceRayPy.type.math.affine.compose3D( self.m_cargo['dll'], I_move, I_2world )
        self.toWorldSet( I_result )
        return True

    def rotateZ( self, P_angle ):
        I_2world = self.toWorldGet()
        I_move = IceRayPy.type.math.affine.rotateZ( self.m_cargo['dll'], P_angle )
        I_result = IceRayPy.type.math.affine.compose3D( self.m_cargo['dll'], I_move, I_2world )
        self.toWorldSet( I_result )
        return True

    def rotateA( self, P_direction : Coord3D, P_angle ):
        I_2world = self.toWorldGet()
        I_move = IceRayPy.type.math.affine.rotateA( self.m_cargo['dll'], P_direction, P_angle )
        I_result = IceRayPy.type.math.affine.compose3D( self.m_cargo['dll'], I_move, I_2world )
        self.toWorldSet( I_result )
        return True

    def rotateD( self, P_pivot : Coord3D, P_direction : Coord3D, P_angle ):
        I_2world = self.toWorldGet()
        I_move = IceRayPy.type.math.affine.rotateD( self.m_cargo['dll'], P_pivot, P_direction, P_angle )
        I_result = IceRayPy.type.math.affine.compose3D( self.m_cargo['dll'], I_move, I_2world )
        self.toWorldSet( I_result )
        return True

class Translate:
    def __init__( self, P_dll  ):
        self.m_cargo = {}
        self.m_cargo['dll'] = P_dll
        self.m_cargo['this'] = self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Translate0()

        # TODOif None == P_center:
        # TODO    self.m_cargo['dll'].IceRayC_Geometry_Affine_Center()
        # TODO
        # TODOif None == P_radius:
        # TODO    self.m_cargo['this'] = IceRayC_Geometry_Affine_Radius( P_radius )
        # TODO    return

    def __del__( self ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Release( self.m_cargo['this'] )

    def child(self):
        return self.m_cargo['child'];

    def child( self, P_child ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Affine_Child( self.m_cargo['this'], P_child.m_cargo['this'] )
        self.m_cargo['child'] = P_child

    def move( self ):
        result = Coord3D()
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Translate_Move_Get( self.m_cargo['this'], AddressOf( result ) )
        return result

    def move( self, P_move : Coord3D ):
        self.m_cargo['dll'].IceRayC_Geometry_Blobby_Element_Translate_Move_Set( self.m_cargo['this'], AddressOf( P_move ) )
        return True
