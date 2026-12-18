#include <stdio.h>
#include <rabbitmq-c/amqp.h>
#include <rabbitmq-c/framing.h>
#include <cjson/cJSON.h>
#include "messaging.h"

void publicar_resultado(amqp_connection_state_t conn,const char * json) {

    amqp_basic_properties_t props;

    props._flags = AMQP_BASIC_CONTENT_TYPE_FLAG |
                    AMQP_BASIC_DELIVERY_MODE_FLAG;

    props.content_type = amqp_cstring_bytes("application/json");

    props.delivery_mode = 2;

    int status = amqp_basic_publish(
        conn,
        1,
        amqp_cstring_bytes("tasks"),
        amqp_cstring_bytes("result"),
        0,
        0,
        &props,
        amqp_cstring_bytes(json)
    );

    if (status != AMQP_STATUS_OK) {
        fprintf(stderr, "Error publishing result: %s\n",
                amqp_error_string2(status));
    }

}

char * crear_json(int id, float resultado){

    cJSON *result = cJSON_CreateObject();

    cJSON_AddNumberToObject(result, "task_id", id);
    cJSON_AddStringToObject(result, "status", "completed");
    cJSON_AddNumberToObject(result, "result", resultado);

    return cJSON_PrintUnformatted(result);

}