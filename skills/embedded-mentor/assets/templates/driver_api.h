#ifndef EXAMPLE_DRIVER_H_
#define EXAMPLE_DRIVER_H_

#include <stdbool.h>
#include <stdint.h>

typedef enum {
    EXAMPLE_OK = 0,
    EXAMPLE_ERR_NOT_INITIALIZED,
    EXAMPLE_ERR_INVALID_ARG,
    EXAMPLE_ERR_TIMEOUT,
    EXAMPLE_ERR_IO,
} example_status_t;

typedef struct {
    uint32_t timeout_ms;
    bool enable_crc;
} example_config_t;

typedef struct {
    int32_t value_milliunits;
    uint32_t timestamp_ms;
} example_sample_t;

example_status_t example_init(const example_config_t *config);
example_status_t example_read(example_sample_t *sample);
example_status_t example_self_test(void);

/*
 * Document for real drivers:
 * - blocking behavior;
 * - ISR safety;
 * - thread safety;
 * - ownership of buffers and handles;
 * - units and scaling;
 * - reset, low-power, and error recovery behavior.
 */

#endif  /* EXAMPLE_DRIVER_H_ */
