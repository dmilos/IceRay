#include <algorithm>
#include "./system.hpp"
#include "../rtss/list.hpp"

#include "math/math.hpp"

using namespace GS_DDMRM::S_IceRay::S_geometry::S_blobby;


struct GC_system::C_intersect
 {
  C_intersect()
   {
    M_hit = false;
    GC_system::T_coefficient::Fs_reset( M_coefficient );
   }
  bool M_hit;
  GC_system::T_coefficient::T_typedef M_coefficient;
 };


GC_system::GC_system()
 {
  M2_compartment =  0;
  M2_rtss =  nullptr;
  F_rtss( new GS_DDMRM::S_IceRay::S_geometry::S_RTSS::GC_list );
 }

GC_system::~GC_system( )
 {
 }

bool GC_system::Fv_intersect
 (
   T_scalar     & P_lambda
  ,T_state      & P_state
  ,T_ray   const& P_ray
 )const
 {
  static T_scalar Is_epsilon              = 1e-8;// T_scalar( std::numeric_limits<T_scalar>::epsilon() );
  static T_scalar Is_epsilon_quartic      = 1e-10;
  static T_scalar Is_epsilon_lambda       = 1e-5; // 9.018249101e-06
  static T_scalar Is_epsilon_coefficient  = 1e-8;
  static T_scalar Is_infinity = 1e+8;

  // DEBUG T_coord I_point;
  C_intersect &I_state_this    = P_state.F_content<C_intersect>();
  T_state      I_state_element;  P_state.F_tail<C_intersect>( I_state_element );
  T_state      I_state_rtss;     I_state_element.F_tail( I_state_rtss, M2_compartment );

  T_rtss::T_list   const& I_owners = M2_rtss->Fv_owners( P_ray.M_origin );

  I_state_this.M_hit = false;
  T_coefficient::Fs_reset( I_state_this.M_coefficient );
  I_state_this.M_coefficient[0] = -1;

  T_coefficient::T_typedef I_coefficient;
  for( auto const& I_index : I_owners )
   {
    auto & I_element = M2_element[ I_index ];
    if( T_element::En_in != I_element->Fv_inside( P_ray.M_origin ) )
     {
      continue;
     }

    I_element->Fv_reset( I_state_element );
    if( false == I_element->Fv_coefficient( I_coefficient, I_state_element, P_ray ) )
     {
      continue;
     }
    T_coefficient::Fs_accumulate( I_state_this.M_coefficient, I_coefficient );
   }

  T_scalar I_lambda = Is_infinity;
  T_scalar I_pass = 0;
  T_rtss::T_fragment I_fragment;
  T_ray I_ray( P_ray );

  T_scalar I_root[4];
  std::array<T_scalar,5> I_optimal;
  while( true == M2_rtss->Fv_intersect( I_lambda, I_state_rtss, I_ray ) )
   {
    // DEBUG ::math::linear::vector::combine( I_point, I_ray.M_origin,            I_pass, I_ray.M_direction );
    // DEBUG ::math::linear::vector::combine( I_point, I_ray.M_origin, I_lambda         , I_ray.M_direction );
    // DEBUG ::math::linear::vector::combine( I_point, P_ray.M_origin, I_lambda + I_pass, I_ray.M_direction );

    ::math::polynomial::optimize<T_scalar,5>( I_optimal, I_state_this.M_coefficient, 1e-5 );

    int I_count = ::math::polynomial::quartic::solve::general( I_root, I_optimal.data(), Is_epsilon_coefficient );

    for( int I_index=0; I_index < I_count; ++I_index )
     {
      T_scalar I_zero = ::math::polynomial::evaluate( I_root[I_index], I_optimal );

      T_scalar const& I_current = I_root[I_index]- I_pass;

      if( I_current < Is_epsilon_lambda )
       {
        continue;
       }

      if( I_lambda < I_current )
       {
        continue;
       }

      I_lambda = I_current;
      I_state_this.M_hit = true;
    // DEBUG ::math::linear::vector::combine( I_point, I_ray.M_origin,            I_pass, I_ray.M_direction );
    // DEBUG ::math::linear::vector::combine( I_point, I_ray.M_origin, I_lambda         , I_ray.M_direction );
    // DEBUG ::math::linear::vector::combine( I_point, I_ray.M_origin, I_lambda + I_pass, I_ray.M_direction );
    // DEBUG ::math::linear::vector::combine( I_point, P_ray.M_origin,            I_pass, I_ray.M_direction );
    // DEBUG ::math::linear::vector::combine( I_point, P_ray.M_origin, I_lambda         , I_ray.M_direction );
    // DEBUG ::math::linear::vector::combine( I_point, P_ray.M_origin, I_lambda + I_pass, I_ray.M_direction );
    }

    if( true == I_state_this.M_hit )
     {
      auto I_L = I_pass + I_lambda;
      if( I_L < P_lambda )
       {
        P_lambda = I_L;
        return I_state_this.M_hit = true;
       }
      return I_state_this.M_hit = false;
     }

    ::math::linear::vector::combine( I_ray.M_origin, I_ray.M_origin, I_lambda, I_ray.M_direction );
    I_pass += I_lambda;
    I_lambda = Is_infinity;

    if( true == M2_rtss->Fv_fragment( I_fragment, I_state_rtss ) )
     {
      auto const& I_element = M2_element[ I_fragment.M_index ];
      if( true == I_element->Fv_coefficient( I_coefficient, I_fragment.M_state, P_ray ) )
       {
        T_coefficient::Fs_accumulate( I_state_this.M_coefficient, I_coefficient );
       }
     }
   }

  return I_state_this.M_hit = false;
 }

void GC_system::Fv_normal
 (
   T_coord       & P_normal
  ,T_coord  const& P_point
  ,T_state  const& P_state
 )const
 {
  P_normal[0]=0;
  P_normal[1]=0;
  P_normal[2]=0;

  T_rtss::T_list const& I_owners =  M2_rtss->Fv_owners( P_point );

  T_coord I_normal;

  for( auto const& I_index : I_owners )
   {
    M2_element[ I_index ]->Fv_normal( I_normal, P_point, P_state );
    ::math::linear::vector::addition( P_normal, I_normal );
   }

  ::math::linear::vector::length( P_normal, T_scalar(1) );
 }

GC_system::T_location GC_system::Fv_inside
 (
  T_coord const& P_point
 )const
 {
  T_rtss::T_list const& I_owners =  M2_rtss->Fv_owners( P_point );

  T_scalar I_summae = 0;
  for( auto const& I_index : I_owners )
   {
    auto & I_element = M2_element[ I_index ];
    if( T_element::En_in != I_element->Fv_inside( P_point ) )
     {
      continue;
     }

    I_summae += I_element->Fv_intensity( P_point );
   }

  return ( I_summae < T_scalar(1)? En_out: En_in );
 }

void
GC_system::Fv_reset( T_state &P_state )const
 {
  C_intersect &I_intersect = P_state.F_content<C_intersect>();
  I_intersect.M_hit = false;
  T_coefficient::Fs_reset( I_intersect.M_coefficient );
  return;
 }

GC_system::T_size
GC_system::Fv_weight( )const
 {
  T_size Ir_weigh = 0;

  Ir_weigh += sizeof( C_intersect );
  Ir_weigh += M2_compartment;
  Ir_weigh += M2_rtss->Fv_weight();

  return Ir_weigh;
 }

bool GC_system::F_push( T_element * P_element )
 {
  M2_compartment = std::max( M2_compartment, P_element->Fv_weight() );
  M2_element.push_back( P_element );

  M2_rtss->Fv_push( P_element );
  T_geometry::F1_box( M2_rtss->F_box() );
  return true;
 }

bool GC_system::F_rtss( T_rtss * P_rtss )
 {
  M2_rtss = P_rtss;
  for( auto & I_element: M2_element )
   {
    M2_rtss->Fv_push( I_element );
   }
  return true;
 }

