/* simple.glsl

simple diffuse lighting based on laberts cosine law; see e.g.:
    http://en.wikipedia.org/wiki/Lambertian_reflectance
    http://en.wikipedia.org/wiki/Lambert%27s_cosine_law
*/
---VERTEX SHADER-------------------------------------------------------
#ifdef GL_ES
    precision highp float;
#endif

attribute vec2 v_tc0;  //sau in loc de v_tc0 sa pun v_texcoord0  // texture coordinate from OBJ
varying vec2 v_texcoord0;      // pass to fragment shader

attribute vec3  v_pos;
attribute vec3  v_normal;

uniform mat4 modelview_mat;
uniform mat4 projection_mat;

varying vec4 normal_vec;
varying vec4 vertex_pos;

void main (void) {
    //compute vertex position in eye_space and normalize normal vector
    vertex_pos = modelview_mat * vec4(v_pos,1.0);
    normal_vec = vec4(v_normal,0.0);
	v_texcoord0=v_tc0;
    gl_Position = projection_mat * vertex_pos;
}


---FRAGMENT SHADER-----------------------------------------------------
#ifdef GL_ES
    precision highp float;
#endif

varying vec4 normal_vec;
varying vec4 vertex_pos;
varying vec2 v_texcoord0;

uniform mat4 normal_mat;
uniform sampler2D texture0;

void main (void){
    //correct normal, and compute light vector (assume light at the eye)
	
    vec4 v_normal = normalize( normal_mat * normal_vec ) ;
    vec4 v_light = normalize( vec4(0,0,0,1) - vertex_pos );
    //reflectance based on lamberts law of cosine
    float theta = clamp(dot(v_normal, v_light), 0.0, 1.0);
	vec4 tex = texture2D(texture0, v_texcoord0);
	//gl_FragColor = vec4(fract(v_texcoord0.x), fract(v_texcoord0.y), 0.0, 1.0);
	//gl_FragColor = texture2D(texture0, v_texcoord0);
    gl_FragColor = tex * vec4(theta, theta, theta, 1.0);
	//gl_FragColor = texture2D(texture0, v_texcoord0);
}