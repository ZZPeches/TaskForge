#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <rabbitmq-c/amqp.h>
#include <rabbitmq-c/tcp_socket.h>
#include <rabbitmq-c/framing.h>
#include <cjson/cJSON.h>
#include "calculo.h"
#include "messaging.h"

typedef enum {
    CALCULO_PI
} TaskType;

int check_reply(amqp_rpc_reply_t reply, const char *operation) {

    if (reply.reply_type != AMQP_RESPONSE_NORMAL) {
        fprintf(stderr, "Error during %s (reply_type=%d)\n",
                operation, reply.reply_type);

        if (reply.reply_type == AMQP_RESPONSE_LIBRARY_EXCEPTION) {
            fprintf(stderr, "Library error: %s\n",
                    amqp_error_string2(reply.library_error));
        }

        return 0;
    }

    return 1;
}

int main() {

    amqp_connection_state_t conn = amqp_new_connection();
    amqp_socket_t *socket = amqp_tcp_socket_new(conn);

    if (!socket) {
        fprintf(stderr, "Cannot create socket\n");
        return EXIT_FAILURE;
    }

    // TCP connection
    int status = amqp_socket_open(socket, "localhost", 5672);

    if (status != AMQP_STATUS_OK) {
        fprintf(stderr, "Socket error: %s\n",
                amqp_error_string2(status));
        return EXIT_FAILURE;
    }

    printf("Connected to RabbitMQ\n");

    // Login
    amqp_rpc_reply_t reply = amqp_login(
        conn,
        "/",
        0,
        131072,
        60,
        AMQP_SASL_METHOD_PLAIN,
        "taskforge",
        "taskforge_dev"
    );

    if (!check_reply(reply, "login")) {
        return EXIT_FAILURE;
    }

    printf("Authenticated successfully\n");

    // Open channel
    amqp_channel_open(conn, 1);

    if (!check_reply(amqp_get_rpc_reply(conn), "channel open")) {
        return EXIT_FAILURE;
    }

    // Subscribe to queue
    amqp_basic_consume(
        conn,
        1,
        amqp_cstring_bytes("CPU_queue"),
        amqp_empty_bytes,
        0,
        0,
        0,
        amqp_empty_table
    );

    if (!check_reply(amqp_get_rpc_reply(conn), "basic consume")) {
        return EXIT_FAILURE;
    }

    printf("Consuming messages from CPU_queue...\n");

    while (1) {

        amqp_envelope_t envelope;

        amqp_maybe_release_buffers(conn);

        reply = amqp_consume_message(
            conn,
            &envelope,
            NULL,
            0
        );

        if (!check_reply(reply, "consume message")) {
            continue;
        }

        printf("Message size: %lu bytes\n",
                (unsigned long) envelope.message.body.len);

        printf("Received: %.*s\n",
                (int) envelope.message.body.len,
                (char *) envelope.message.body.bytes);

        cJSON *root = cJSON_Parse((const char *) envelope.message.body.bytes);

        if (root == NULL) {
            printf("Invalid JSON\n");
            continue;
        }

        cJSON *title = cJSON_GetObjectItemCaseSensitive(root, "title");
        cJSON *id = cJSON_GetObjectItemCaseSensitive(root, "id");
        TaskType task_type;

        if(strcmp(title->valuestring,"calculo_pi") == 0){
            task_type = CALCULO_PI;
        }

        float resultado = 0.0;

        // Execute task here
        switch (task_type)
        {
        case CALCULO_PI:
            resultado = calcular_pi(1000000000);
            printf("Resultado de calcular_pi: %f\n", resultado);
            break;
        default:
            break;
        }

        // Acknowledge message
        amqp_basic_ack(
            conn,
            1,
            envelope.delivery_tag,
            0
        );

        const char *result = crear_json(id->valueint, resultado);
        publicar_resultado(conn, result);

        free(result);
        amqp_destroy_envelope(&envelope);
    }

    amqp_channel_close(conn, 1, AMQP_REPLY_SUCCESS);
    amqp_connection_close(conn, AMQP_REPLY_SUCCESS);
    amqp_destroy_connection(conn);

    return EXIT_SUCCESS;
}