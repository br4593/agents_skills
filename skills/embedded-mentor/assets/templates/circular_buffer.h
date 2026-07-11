#ifndef CIRCULAR_BUFFER_H_
#define CIRCULAR_BUFFER_H_

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct {
    uint8_t *data;
    size_t capacity;
    volatile size_t head;
    volatile size_t tail;
} circular_buffer_t;

bool CircularBufferInit(circular_buffer_t *buffer, uint8_t *storage, size_t capacity);
bool CircularBufferPush(circular_buffer_t *buffer, uint8_t value);
bool CircularBufferPop(circular_buffer_t *buffer, uint8_t *value);
size_t CircularBufferCount(const circular_buffer_t *buffer);
size_t CircularBufferUsableCapacity(const circular_buffer_t *buffer);

/*
 * This template assumes single producer and single consumer.
 * One slot is intentionally left unused to distinguish full from empty, so
 * usable capacity is capacity - 1. Initialization fails for capacity < 2.
 * Review atomicity for the target before sharing between ISR and main/task code.
 */

#endif  /* CIRCULAR_BUFFER_H_ */
